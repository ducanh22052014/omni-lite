import os
import json
import requests
from flask import Flask, render_template, request, Response, jsonify, stream_with_context

app = Flask(__name__)
API_KEY = os.environ.get("GEMINI_API_KEY")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    msg = data.get("msg", "")
    img = data.get("img", "")
    hist = data.get("history", [])[-20:]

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
    for m in hist:
        role = "model" if m["role"] in ("model", "assistant") else "user"
        contents.append({"role": role, "parts": [{"text": m["content"]}]})

    user_parts = []
    if img and "," in img:
        user_parts.append({
            "inline_data": {
                "mime_type": "image/jpeg",
                "data": img.split(",", 1)[1]
            }
        })
    user_parts.append({"text": msg or "Hãy xem và nhận xét tự nhiên về bức ảnh này."})
    contents.append({"role": "user", "parts": user_parts})

    def generate():
        try:
            host = "https://generativelanguage." + "googleapis.com"
            path = "/v1beta/models/gemini-3.5-flash-lite:streamGenerateContent?alt=sse&key=" + str(API_KEY)
            payload = {
                "systemInstruction": {"parts": [{"text": sys_msg}]},
                "contents": contents,
                "generationConfig": {"temperature": 0.75, "maxOutputTokens": 8192}
            }
            with requests.post(host + path, json=payload, stream=True, timeout=60) as r:
                r.encoding = "utf-8"
                if r.status_code != 200:
                    yield f"\nLỗi API ({r.status_code}): {r.text}"
                    return
                for line in r.iter_lines(decode_unicode=True):
                    if line and line.startswith("data: "):
                        try:
                            obj = json.loads(line[6:])
                            if obj.get("promptFeedback", {}).get("blockReason"):
                                yield "Tôi không thể hỗ trợ yêu cầu này vì lý do an toàn."
                                return
                            cands = obj.get("candidates", [])
                            if not cands:
                                continue
                            if cands[0].get("finishReason") in ("SAFETY", "PROHIBITED_CONTENT"):
                                yield "\n\nTôi không thể tiếp tục nội dung này vì lý do an toàn."
                                return
                            for p in cands[0].get("content", {}).get("parts", []):
                                if "text" in p:
                                    yield p["text"]
                        except Exception:
                            continue
        except Exception as e:
            yield f"\nLỗi kết nối: {str(e)}"

    resp = Response(stream_with_context(generate()), mimetype="text/plain")
    resp.headers["Cache-Control"] = "no-cache"
    resp.headers["X-Accel-Buffering"] = "no"
    return resp

@app.route("/generate-image", methods=["POST"])
def generate_image():
    data = request.json
    prompt = data.get("prompt", "").strip()
    if not prompt:
        return jsonify({"error": "Bạn hãy nhập mô tả bức ảnh muốn tạo nhé!"}), 400

    try:
        host = "https://generativelanguage." + "googleapis.com"
        path = "/v1beta/models/gemini-3.5-flash-lite:generateContent?key=" + str(API_KEY)
        p_req = {"contents": [{"role": "user", "parts": [{"text": f"Act as a FLUX prompt engineer: faithfully translate and expand this Vietnamese idea into a detailed English image prompt (30-50 words) with cinematic lighting and rich textures. Do NOT add people or characters unless explicitly mentioned in the input. Output ONLY the final prompt: {prompt}"}]}]}
        r_en = requests.post(host + path, json=p_req, timeout=15)
        en_prompt = prompt
        if r_en.status_code == 200:
            cands = r_en.json().get("candidates", [])
            if cands and "content" in cands[0]:
                en_prompt = cands[0]["content"]["parts"][0]["text"].strip()

        cf_id = os.environ.get("CF_ACCOUNT_ID")
        cf_token = os.environ.get("CF_API_TOKEN")
        if cf_id and cf_token:
            cf_base = "https://api." + "cloudflare.com" + "/client/v4/accounts/"
            cf_url = cf_base + cf_id + "/ai/run/@cf/black-forest-labs/flux-1-schnell"
            r_cf = requests.post(
                cf_url,
                headers={"Authorization": f"Bearer {cf_token}"},
                json={"prompt": en_prompt, "steps": 4},
                timeout=30
            )
            if r_cf.status_code == 200:
                img_b64 = r_cf.json().get("result", {}).get("image")
                if img_b64:
                    return jsonify({
                        "en_prompt": en_prompt,
                        "image_data": f"data:image/jpeg;base64,{img_b64}"
                    })

        return jsonify({"en_prompt": en_prompt})
    except Exception as e:
        return jsonify({"error": f"Lỗi tạo ảnh: {str(e)}"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7860)
