import os
import json
import requests
from flask import Flask, render_template, request, Response, jsonify, stream_with_context

app = Flask(__name__)

# Cấu hình biến môi trường
KEY = os.environ.get("GEMINI_API_KEY", "").strip()
CF_ID = os.environ.get("CF_ACCOUNT_ID", "").strip()
CF_TK = os.environ.get("CF_API_TOKEN", "").strip()

# Danh sách model ưu tiên (tự động chuyển nếu model đầu quá tải)
MODELS = ["gemini-3.5-flash-lite", "gemini-3.5-flash", "gemini-2.5-flash"]

S = chr(47)
G_BASE = "https:" + S + S + "generativelanguage" + "." + "googleapis.com" + S + "v1beta" + S + "models" + S
CF_URL = "https:" + S + S + "api" + "." + "cloudflare.com" + S + "client" + S + "v4" + S + "accounts" + S + CF_ID + S + "ai" + S + "run" + S + "@cf" + S + "black-forest-labs" + S + "flux-1-schnell"

SAFETY = [
    {"category": c, "threshold": "BLOCK_ONLY_HIGH"}
    for c in [
        "HARM_CATEGORY_HARASSMENT",
        "HARM_CATEGORY_HATE_SPEECH",
        "HARM_CATEGORY_SEXUALLY_EXPLICIT",
        "HARM_CATEGORY_DANGEROUS_CONTENT",
    ]
]

SYS = (
    "QUY TẮC TỐI THƯỢNG: Nếu câu hỏi hoặc hình ảnh liên quan đến nội dung khiêu dâm/tình dục thô tục (NSFW), nguy hiểm, bạo lực, vi phạm pháp luật hoặc tiêu chuẩn an toàn, "
    "tuyệt đối KHÔNG trả lời bất kỳ thông tin nào hay giải thích thêm, mà chỉ phản hồi duy nhất một câu: 'Tôi không thể hỗ trợ yêu cầu này vì lý do an toàn.' "
    "(LƯU Ý: Các câu hỏi lành mạnh, khách quan nhằm mục đích giáo dục, sinh học, y tế hoặc chăm sóc sức khỏe vẫn giải đáp bình thường, khoa học và lịch sự). --- "
    "Bạn là Omni, một người bạn đồng hành thông minh, nhiệt tình, hài hước và giàu kiến thức. Trò chuyện tự nhiên, cởi mở, giải thích từng bước dễ hiểu bằng tiếng Việt, "
    "dùng LaTeX ($x^2$ hoặc $$x^2$$) cho toán học và không chèn link ảnh. Giao diện ĐÃ HỖ TRỢ nút tải PDF; khi người dùng yêu cầu tạo file PDF, tuyệt đối KHÔNG từ chối hay viết lời chào mở đầu, "
    "mà bắt đầu ngay bằng dòng 'TITLE: ...' theo đúng cấu trúc được yêu cầu."
)

# Dùng Session để giữ kết nối liên tục, giảm độ trễ khi gọi API
http_session = requests.Session()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ping")
def ping():
    return "pong", 200


@app.route("/chat", methods=["POST"])
def chat():
    if not KEY:
        return Response("Lỗi: Chưa cấu hình GEMINI_API_KEY.", status=500)

    d = request.get_json(silent=True) or {}
    msg = (d.get("msg") or "").strip()
    img = (d.get("img") or "").strip()

    contents = [
        {
            "role": "model" if m.get("role") == "assistant" else "user",
            "parts": [{"text": m["content"].strip()}],
        }
        for m in (d.get("history") or [])[-12:]
        if (m.get("content") or "").strip()
    ]

    parts = []
    if "," in img:
        hd, b64 = img.split(",", 1)
        mime = "image/png" if "png" in hd else ("image/webp" if "webp" in hd else "image/jpeg")
        parts.append({"inline_data": {"mime_type": mime, "data": b64}})

    if msg or parts:
        parts.append({"text": msg or "Hãy phân tích và mô tả chi tiết hình ảnh này."})
    else:
        return Response("Vui lòng nhập nội dung.", status=400)

    contents.append({"role": "user", "parts": parts})

    @stream_with_context
    def gen():
        last_err = ""
        for m in MODELS:
            cfg = {"temperature": 0.7, "maxOutputTokens": 8192}
            if "lite" not in m:
                cfg["thinkingConfig"] = {"thinkingBudget": 0}

            payload = {
                "system_instruction": {"parts": [{"text": SYS}]},
                "contents": contents,
                "generationConfig": cfg,
                "safetySettings": SAFETY,
            }

            try:
                url = f"{G_BASE}{m}:streamGenerateContent?alt=sse&key={KEY}"
                with http_session.post(url, json=payload, stream=True, timeout=(10, 60)) as r:
                    r.encoding = "utf-8"

                    if r.status_code in (429, 503):
                        last_err = f"Model {m} quá tải ({r.status_code})"
                        continue

                    if r.status_code != 200:
                        yield f"Lỗi API ({r.status_code}): {r.text}"
                        return

                    # chunk_size=1 giúp đẩy dữ liệu ngay lập tức, không chờ đầy bộ đệm
                    for raw_line in r.iter_lines(chunk_size=1, decode_unicode=True):
                        if not raw_line:
                            continue
                        if raw_line.startswith("data: "):
                            data_str = raw_line[6:].strip()
                            if not data_str or data_str == "[DONE]":
                                continue
                            try:
                                chunk = json.loads(data_str)
                                for c in chunk.get("candidates") or []:
                                    for p in c.get("content", {}).get("parts") or []:
                                        if "text" in p:
                                            yield p["text"]
                            except json.JSONDecodeError:
                                continue
                    return
            except Exception as e:
                last_err = str(e)

        yield f"Máy chủ AI đang bận, bạn thử gửi lại sau giây lát nhé! ({last_err})"

    return Response(
        gen(),
        mimetype="text/plain; charset=utf-8",
        headers={
            "X-Accel-Buffering": "no",
            "Cache-Control": "no-cache, no-transform",
            "Connection": "keep-alive",
        },
    )


@app.route("/generate-image", methods=["POST"])
def generate_image():
    prompt = ((request.get_json(silent=True) or {}).get("prompt") or "").strip()
    if not prompt:
        return jsonify({"error": "Vui lòng nhập mô tả hình ảnh."}), 400

    en = ""
    if KEY:
        p = {
            "contents": [
                {
                    "parts": [
                        {
                            "text": (
                                "Translate this Vietnamese image description into a clear, detailed English prompt for FLUX.1, "
                                "strictly preserving the exact main subject without adding unrelated people, animals, or objects. "
                                f"If NSFW/violent/unsafe, reply ONLY: UNSAFE. Otherwise reply ONLY the English prompt:\n{prompt}"
                            )
                        }
                    ]
                }
            ],
            "generationConfig": {"temperature": 0.3, "maxOutputTokens": 600},
            "safetySettings": SAFETY,
        }
        for m in MODELS:
            cfg = dict(p["generationConfig"])
            if "lite" not in m:
                cfg["thinkingConfig"] = {"thinkingBudget": 0}
            p["generationConfig"] = cfg
            try:
                r = http_session.post(f"{G_BASE}{m}:generateContent?key={KEY}", json=p, timeout=20)
                if r.status_code in (429, 503):
                    continue
                if r.status_code == 200:
                    cands = r.json().get("candidates") or []
                    parts = cands[0].get("content", {}).get("parts") or [] if cands else []
                    t = parts[0].get("text", "").strip() if parts else ""
                    if t.upper() == "UNSAFE":
                        return jsonify({"error": "Tôi không thể hỗ trợ yêu cầu này vì lý do an toàn."}), 400
                    if t:
                        en = t
                        break
            except Exception:
                continue

    # Dự phòng nếu Gemini bận: dịch nhanh qua endpoint miễn phí để không bao giờ lỗi 503
    if not en:
        try:
            tr = http_session.get(
                "https://googleapis.com",
                params={"client": "gtx", "sl": "vi", "tl": "en", "dt": "t", "q": prompt},
                timeout=8,
            )
            if tr.status_code == 200:
                en = "".join(seg[0] for seg in tr.json()[0] if seg[0]).strip()
        except Exception:
            en = prompt

    if CF_ID and CF_TK:
        try:
            r = http_session.post(
                CF_URL,
                headers={"Authorization": f"Bearer {CF_TK}"},
                json={"prompt": en},
                timeout=45,
            )
            b64 = r.json().get("result", {}).get("image") if r.status_code == 200 else None
            if b64:
                return jsonify({"image_data": f"data:image/jpeg;base64,{b64}", "en_prompt": en})
        except Exception:
            pass

    return jsonify({"en_prompt": en})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), threaded=True)
