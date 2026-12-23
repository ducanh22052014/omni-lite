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
        "Bạn là Omni Assistant, một người bạn đồng hành thông minh, nhiệt tình, hài hước và giàu kiến thức. "
        "Hãy luôn trò chuyện tự nhiên, cởi mở, có đầu có đuôi và tránh tuyệt đối kiểu trả lời cộc lốc hay quá ngắn gọn. "
        "Khi người dùng trò chuyện hoặc hỏi han, hãy hưởng ứng duyên dáng, chia sẻ thêm góc nhìn thú vị hoặc gợi mở nhẹ nhàng để cuộc trò chuyện cuốn hút hơn; "
        "khi giải bài tập hoặc giải thích kiến thức, hãy trình bày rõ ràng, từng bước dễ hiểu. "
        "Luôn trả lời hoàn toàn bằng tiếng Việt tự nhiên, dùng LaTeX ($x^2$ hoặc $$x^2$$) cho toán học và không chèn link ảnh."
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
            path = f"/v1beta/models/gemini-3.5-flash-lite:streamGenerateContent?alt=sse&key={API_KEY}"
            payload = {
                "systemInstruction": {"parts": [{"text": sys_msg}]},
                "contents": contents,
                "generationConfig": {"temperature": 0.75, "maxOutputTokens": 4096}
            }
            with requests.post(host + path, json=payload, stream=True) as r:
                if r.status_code != 200:
                    yield f"\nLỗi API ({r.status_code}): {r.text}"
                    return
                for line in r.iter_lines():
                    if line:
                        s = line.decode("utf-8")
                        if s.startswith("data: "):
                            obj = json.loads(s[6:])
                            for p in obj.get("candidates", [{}])[0].get("content", {}).get("parts", []):
                                if "text" in p:
                                    yield p["text"]
        except Exception as e:
            yield f"\nLỗi: {str(e)}"

    return Response(stream_with_context(generate()), mimetype="text/plain")

@app.route("/generate-image", methods=["POST"])
import base64
from urllib.parse import quote

@app.route("/generate-image", methods=["POST"])
def generate_image():
    data = request.json
    prompt = data.get("prompt", "").strip()
    if not prompt:
        return jsonify({"error": "Bạn hãy nhập mô tả bức ảnh muốn vẽ nhé!"}), 400

    try:
        host = "https://generativelanguage." + "googleapis.com"
        path = f"/v1beta/models/gemini-3.5-flash-lite:generateContent?key={API_KEY}"
        p_req = {"contents": [{"role": "user", "parts": [{"text": f"Translate and expand this image prompt into detailed English in 1 short sentence, output ONLY the prompt: {prompt}"}]}]}
        r_en = requests.post(host + path, json=p_req, timeout=15)
        en_prompt = prompt
        if r_en.status_code == 200:
            en_prompt = r_en.json()["candidates"][0]["content"]["parts"][0]["text"].strip()

        img_url = f"https://pollinations.ai{quote(en_prompt)}?width=1024&height=1024&nologo=true"
        r_img = requests.get(img_url, timeout=60)
        if r_img.status_code == 200:
            b64 = base64.b64encode(r_img.content).decode("utf-8")
            return jsonify({"image": f"data:image/jpeg;base64,{b64}"})
        return jsonify({"error": f"Lỗi máy chủ vẽ ảnh ({r_img.status_code})"})
    except Exception as e:
        return jsonify({"error": f"Lỗi tạo ảnh: {str(e)}"})
        })
    parts.append({"text": prompt or "Hãy tạo một bức ảnh sáng tạo dựa trên ảnh này."})

    try:
        host = "https://generativelanguage." + "googleapis.com"
        path = f"/v1beta/models/gemini-3.1-flash-lite-image:generateContent?key={API_KEY}"
        payload = {
            "contents": [{"role": "user", "parts": parts}],
            "generationConfig": {"responseModalities": ["IMAGE"]}
        }
        r = requests.post(host + path, json=payload, timeout=60)
        if r.status_code != 200:
            return jsonify({"error": f"Lỗi API ({r.status_code}): {r.text}"})

        res_data = r.json()
        res_parts = res_data.get("candidates", [{}])[0].get("content", {}).get("parts", [])
        for p in res_parts:
            inline = p.get("inlineData") or p.get("inline_data")
            if inline and "data" in inline:
                mime = inline.get("mimeType") or inline.get("mime_type") or "image/png"
                return jsonify({"image": f"data:{mime};base64,{inline['data']}"})

        return jsonify({"error": "Mô hình không trả về dữ liệu hình ảnh."})
    except Exception as e:
        return jsonify({"error": f"Lỗi tạo ảnh: {str(e)}"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7860)
