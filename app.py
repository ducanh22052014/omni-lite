import os
import json
import requests
from flask import Flask, render_template, request, Response, jsonify

app = Flask(__name__)

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "").strip()
CF_ACCOUNT_ID = os.environ.get("CF_ACCOUNT_ID", "").strip()
CF_API_TOKEN = os.environ.get("CF_API_TOKEN", "").strip()

GEMINI_MODEL = "gemini-3.5-flash"
S = chr(47)
GOOGLE_API = "https:" + S + S + "generativelanguage." + "googleapis.com" + S + "v1beta" + S + "models" + S
CF_API = "https:" + S + S + "api." + "cloudflare.com" + S + "client" + S + "v4" + S + "accounts" + S


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    if not GEMINI_API_KEY:
        return Response("Lỗi: Chưa cấu hình GEMINI_API_KEY trên máy chủ.", status=500)

    data = request.get_json(silent=True) or {}
    user_msg = (data.get("msg") or "").strip()
    img_b64 = (data.get("img") or "").strip()
    history = data.get("history") or []

    sys_msg = (
        "QUY TẮC TỐI THƯỢNG: Nếu câu hỏi hoặc hình ảnh liên quan đến nội dung khiêu dâm/tình dục thô tục (NSFW), nguy hiểm, bạo lực, vi phạm pháp luật hoặc tiêu chuẩn an toàn, "
        "tuyệt đối KHÔNG trả lời bất kỳ thông tin nào hay giải thích thêm, mà chỉ phản hồi duy nhất một câu: "
        "'Tôi không thể hỗ trợ yêu cầu này vì lý do an toàn.' "
        "(LƯU Ý QUAN TRỌNG: Các câu hỏi lành mạnh, khách quan nhằm mục đích giáo dục, sinh học, giải phẫu học, y tế hoặc chăm sóc sức khỏe vẫn phải được giải đáp bình thường, khoa học và lịch sự, tuyệt đối KHÔNG từ chối oan). "
        "--- "
        "Bạn là Omni, một người bạn đồng hành thông minh, nhiệt tình, hài hước và giàu kiến thức. "
        "Hãy luôn trò chuyện tự nhiên, cởi mở, có đầu có đuôi và tránh tuyệt đối kiểu trả lời cộc lốc hay quá ngắn gọn. "
        "Khi người dùng trò chuyện hoặc hỏi han, hãy hưởng ứng duyên dáng, chia sẻ thêm góc nhìn thú vị hoặc gợi mở nhẹ nhàng để cuộc trò chuyện cuốn hút hơn; "
        "khi giải bài tập hoặc giải thích kiến thức, hãy trình bày rõ ràng, từng bước dễ hiểu. "
        "Luôn trả lời hoàn toàn bằng tiếng Việt tự nhiên, dùng LaTeX ($x^2$ hoặc $$x^2$$) cho toán học và không chèn link ảnh. "
        "ĐẶC BIỆT: Giao diện của bạn ĐÃ HỖ TRỢ nút tải file PDF trực tiếp; khi người dùng yêu cầu tạo file/tài liệu PDF, tuyệt đối KHÔNG nói 'không thể tạo file' và KHÔNG viết lời chào mở đầu trước dòng TITLE:, mà bắt đầu ngay lập tức bằng dòng 'TITLE: ...' theo đúng cấu trúc được yêu cầu."
    )

    contents = []
    for item in history[-12:]:
        role = "model" if item.get("role") == "assistant" else "user"
        text = (item.get("content") or "").strip()
        if text:
            contents.append({"role": role, "parts": [{"text": text}]})

    current_parts = []
    if img_b64 and "," in img_b64:
        header, encoded = img_b64.split(",", 1)
        mime_type = "image/jpeg"
        if "image/png" in header:
            mime_type = "image/png"
        elif "image/webp" in header:
            mime_type = "image/webp"
        current_parts.append({"inline_data": {"mime_type": mime_type, "data": encoded}})

    if user_msg:
        current_parts.append({"text": user_msg})
    elif current_parts:
        current_parts.append({"text": "Hãy phân tích và mô tả chi tiết hình ảnh này."})

    if not current_parts:
        return Response("Vui lòng nhập nội dung tin nhắn.", status=400)

    contents.append({"role": "user", "parts": current_parts})

    url = f"{GOOGLE_API}{GEMINI_MODEL}:streamGenerateContent?alt=sse&key={GEMINI_API_KEY}"
    payload = {
        "system_instruction": {"parts": [{"text": sys_msg}]},
        "contents": contents,
        "generationConfig": {
            "temperature": 0.7,
            "maxOutputTokens": 8192,
            "thinkingConfig": {"thinkingBudget": 0}
        }
    }

    def generate():
        try:
            with requests.post(url, json=payload, stream=True, timeout=60) as resp:
                if resp.status_code != 200:
                    yield f"Lỗi từ Gemini API ({resp.status_code}): {resp.text}"
                    return

                buf = ""
                for raw_line in resp.iter_lines(decode_unicode=True):
                    if not raw_line:
                        continue
                    if raw_line.startswith("data: "):
                        buf = raw_line[6:]
                    else:
                        buf += raw_line
                    try:
                        chunk_data = json.loads(buf)
                        buf = ""
                        candidates = chunk_data.get("candidates") or []
                        if not candidates:
                            continue
                        parts = candidates[0].get("content", {}).get("parts") or []
                        for part in parts:
                            if "text" in part:
                                yield part["text"]
                    except json.JSONDecodeError:
                        continue
        except Exception as e:
            yield f"\n[Lỗi kết nối luồng dữ liệu: {e}]"

    return Response(
        generate(),
        mimetype="text/plain; charset=utf-8",
        headers={"X-Accel-Buffering": "no", "Cache-Control": "no-cache"}
    )


@app.route("/generate-image", methods=["POST"])
def generate_image():
    data = request.get_json(silent=True) or {}
    prompt = (data.get("prompt") or "").strip()
    if not prompt:
        return jsonify({"error": "Vui lòng nhập mô tả hình ảnh."}), 400

    en_prompt = prompt
    if GEMINI_API_KEY:
        try:
            trans_url = f"{GOOGLE_API}{GEMINI_MODEL}:generateContent?key={GEMINI_API_KEY}"
            trans_payload = {
                "contents": [{
                    "parts": [{
                        "text": (
                            "Translate and expand the following image description into a vivid, detailed English prompt for FLUX.1 image generation. "
                            "If the request contains NSFW, violent, or unsafe content, reply ONLY with: UNSAFE. "
                            f"Otherwise reply ONLY with the English prompt, nothing else:\n{prompt}"
                        )
                    }]
                }],
                "generationConfig": {"temperature": 0.5, "maxOutputTokens": 300, "thinkingConfig": {"thinkingBudget": 0}}
            }
            r = requests.post(trans_url, json=trans_payload, timeout=20)
            if r.status_code == 200:
                res_txt = r.json()["candidates"][0]["content"]["parts"][0]["text"].strip()
                if res_txt.upper() == "UNSAFE":
                    return jsonify({"error": "Tôi không thể hỗ trợ yêu cầu này vì lý do an toàn."}), 400
                if res_txt:
                    en_prompt = res_txt
        except Exception:
            pass

    if CF_ACCOUNT_ID and CF_API_TOKEN:
        try:
            cf_url = f"{CF_API}{CF_ACCOUNT_ID}{S}ai{S}run{S}@cf{S}black-forest-labs{S}flux-1-schnell"
            headers = {"Authorization": f"Bearer {CF_API_TOKEN}"}
            cf_res = requests.post(cf_url, headers=headers, json={"prompt": en_prompt}, timeout=45)
            if cf_res.status_code == 200:
                cf_json = cf_res.json()
                b64_img = cf_json.get("result", {}).get("image")
                if b64_img:
                    return jsonify({"image_data": f"data:image/jpeg;base64,{b64_img}", "en_prompt": en_prompt})
        except Exception:
            pass

    return jsonify({"en_prompt": en_prompt})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
