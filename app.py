import os, json, requests
from flask import Flask, render_template, request, Response, jsonify

app = Flask(__name__)
KEY = os.environ.get("GEMINI_API_KEY", "").strip()
CF_ID = os.environ.get("CF_ACCOUNT_ID", "").strip()
CF_TK = os.environ.get("CF_API_TOKEN", "").strip()

MODELS = ["gemini-3.5-flash-lite", "gemini-3.5-flash"]
S = chr(47)
G_BASE = "https:" + S + S + "generativelanguage" + "." + "googleapis.com" + S + "v1beta" + S + "models" + S
CF_URL = "https:" + S + S + "api" + "." + "cloudflare.com" + S + "client" + S + "v4" + S + "accounts" + S + CF_ID + S + "ai" + S + "run" + S + "@cf" + S + "black-forest-labs" + S + "flux-1-schnell"
SAFETY = [{"category": c, "threshold": "BLOCK_ONLY_HIGH"} for c in ["HARM_CATEGORY_HARASSMENT", "HARM_CATEGORY_HATE_SPEECH", "HARM_CATEGORY_SEXUALLY_EXPLICIT", "HARM_CATEGORY_DANGEROUS_CONTENT"]]

SYS = (
    "QUY TẮC TỐI THƯỢNG: Nếu câu hỏi hoặc hình ảnh liên quan đến nội dung khiêu dâm/tình dục thô tục (NSFW), nguy hiểm, bạo lực, vi phạm pháp luật hoặc tiêu chuẩn an toàn, "
    "tuyệt đối KHÔNG trả lời bất kỳ thông tin nào hay giải thích thêm, mà chỉ phản hồi duy nhất một câu: 'Tôi không thể hỗ trợ yêu cầu này vì lý do an toàn.' "
    "(LƯU Ý: Các câu hỏi lành mạnh, khách quan nhằm mục đích giáo dục, sinh học, y tế hoặc chăm sóc sức khỏe vẫn giải đáp bình thường, khoa học và lịch sự). --- "
    "Bạn là Omni, một người bạn đồng hành thông minh, nhiệt tình, hài hước và giàu kiến thức. Trò chuyện tự nhiên, cởi mở, giải thích từng bước dễ hiểu bằng tiếng Việt, "
    "dùng LaTeX ($x^2$ hoặc $$x^2$$) cho toán học và không chèn link ảnh. Giao diện ĐÃ HỖ TRỢ nút tải PDF; khi người dùng yêu cầu tạo file PDF, tuyệt đối KHÔNG từ chối hay viết lời chào mở đầu, "
    "mà bắt đầu ngay bằng dòng 'TITLE: ...' theo đúng cấu trúc được yêu cầu."
)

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
    msg, img = (d.get("msg") or "").strip(), (d.get("img") or "").strip()
    contents = [{"role": "model" if m.get("role") == "assistant" else "user", "parts": [{"text": m["content"].strip()}]} for m in (d.get("history") or [])[-12:] if (m.get("content") or "").strip()]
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

    def gen():
        last_err = ""
        for m in MODELS:
            cfg = {"temperature": 0.7, "maxOutputTokens": 8192}
            if "lite" not in m:
                cfg["thinkingConfig"] = {"thinkingBudget": 0}
            payload = {"system_instruction": {"parts": [{"text": SYS}]}, "contents": contents, "generationConfig": cfg, "safetySettings": SAFETY}
            try:
                with requests.post(f"{G_BASE}{m}:streamGenerateContent?alt=sse&key={KEY}", json=payload, stream=True, timeout=60) as r:
                    r.encoding = "utf-8"
                    if r.status_code in (429, 503):
                        last_err = f"Model {m} quá tải ({r.status_code})"
                        continue
                    if r.status_code != 200:
                        yield f"Lỗi API ({r.status_code}): {r.text}"; return
                    buf = ""
                    for line in r.iter_lines(decode_unicode=True):
                        if not line: continue
                        buf = line[6:] if line.startswith("data: ") else buf + line
                        try:
                            chunk = json.loads(buf); buf = ""
                            for c in chunk.get("candidates") or []:
                                for p in c.get("content", {}).get("parts") or []:
                                    if "text" in p: yield p["text"]
                        except json.JSONDecodeError:
                            continue
                    return
            except Exception as e:
                last_err = str(e)
        yield f"Máy chủ AI đang bận, bạn thử gửi lại sau giây lát nhé! ({last_err})"

    return Response(gen(), mimetype="text/plain; charset=utf-8", headers={"X-Accel-Buffering": "no", "Cache-Control": "no-cache"})

@app.route("/generate-image", methods=["POST"])
def generate_image():
    prompt = ((request.get_json(silent=True) or {}).get("prompt") or "").strip()
    if not prompt:
        return jsonify({"error": "Vui lòng nhập mô tả hình ảnh."}), 400
    en = ""
    if KEY:
        p = {"contents": [{"parts": [{"text": f"Translate this Vietnamese image description into a clear, detailed English prompt for FLUX.1, strictly preserving the exact main subject without adding unrelated people, animals, or objects. If NSFW/violent/unsafe, reply ONLY: UNSAFE. Otherwise reply ONLY the English prompt:\n{prompt}"}]}], "generationConfig": {"temperature": 0.3, "maxOutputTokens": 250}}
        for m in MODELS:
            try:
                r = requests.post(f"{G_BASE}{m}:generateContent?key={KEY}", json=p, timeout=20)
                if r.status_code in (429, 503):
                    continue
                if r.status_code == 200:
                    t = r.json()["candidates"][0]["content"]["parts"][0]["text"].strip()
                    if t.upper() == "UNSAFE":
                        return jsonify({"error": "Tôi không thể hỗ trợ yêu cầu này vì lý do an toàn."}), 400
                    if t:
                        en = t
                        break
            except Exception:
                continue
    if not en:
        return jsonify({"error": "Máy chủ dịch mô tả đang bận, bạn thử bấm gửi lại nhé!"}), 503
    if CF_ID and CF_TK:
        try:
            r = requests.post(CF_URL, headers={"Authorization": f"Bearer {CF_TK}"}, json={"prompt": en}, timeout=45)
            b64 = r.json().get("result", {}).get("image") if r.status_code == 200 else None
            if b64:
                return jsonify({"image_data": f"data:image/jpeg;base64,{b64}", "en_prompt": en})
        except Exception:
            pass
    return jsonify({"en_prompt": en})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
