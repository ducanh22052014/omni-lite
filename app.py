import os
import json
import base64
import requests
from urllib.parse import quote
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
def generate_image():
    data = request.json
    prompt = data.get("prompt", "").strip()
    if not prompt:
        return jsonify({"error": "Bạn hãy nhập mô tả bức ảnh muốn vẽ nhé!"}), 400

    try:
        slash = chr(47)
        host = "https://generativelanguage." + "googleapis.com"
        path = f"{slash}v1beta{slash}models{slash}gemini-3.5-flash-lite:generateContent?key={API_KEY}"
        p_req = {"contents": [{"role": "user", "parts": [{"text": f"Translate and expand this image prompt into detailed English in 1 short sentence, output ONLY the prompt: {prompt}"}]}]}
        r_en = requests.post(host + path, json=p_req, timeout=15)
        en_prompt = prompt
        if r_en.status_code == 200:
            en_prompt = r_en.json()["candidates"][0]["content"]["parts"][0]["text"].strip()

        seed = int.from_bytes(os.urandom(3), "big")
        p_base = "https:" + slash * 2 + "image.pollinations.ai" + slash + "prompt" + slash
        af_base = "https:" + slash * 2 + "api.airforce" + slash + "imagine2?prompt="

        sources = [
            f"{p_base}{quote(en_prompt)}?width=1024&height=1024&nologo=true&model=flux&seed={seed}",
            f"{p_base}{quote(en_prompt)}?width=1024&height=1024&nologo=true&model=turbo&seed={seed}",
            f"{af_base}{quote(en_prompt)}&model=flux"
        ]

        for url in sources:
            try:
                r_img = requests.get(url, timeout=25)
                if r_img.status_code == 200 and r_img.headers.get("Content-Type", "").startswith("image/") and len(r_img.content) > 1000:
                    b64 = base64.b64encode(r_img.content).decode("utf-8")
                    return jsonify({"image": f"data:image/jpeg;base64,{b64}"})
            except Exception:
                continue

        return jsonify({"error": "Không thể kết nối tới các máy chủ vẽ ảnh lúc này."})
    except Exception as e:
        return jsonify({"error": f"Lỗi tạo ảnh: {str(e)}"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7860)
