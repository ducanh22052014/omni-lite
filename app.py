import os
import json
import requests
from flask import Flask, render_template, request, Response, stream_with_context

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
        "Bạn là Omni, một trợ lý AI thông minh, nhạy bén và gần gũi. "
        "Hãy bắt nhịp đúng cảm xúc và tông giọng của người dùng: nếu họ đùa vui hoặc kể chuyện hài, hãy hưởng ứng tự nhiên, hài hước và thông minh; "
        "nếu họ trò chuyện ngắn gọn, hãy đáp lại súc tích như một người bạn; "
        "chỉ khi họ hỏi kiến thức, giải bài tập hoặc yêu cầu phân tích mới trình bày chi tiết, có cấu trúc rõ ràng. "
        "Luôn trả lời hoàn toàn bằng tiếng Việt tự nhiên, không dùng tiếng Trung hay lặp từ. "
        "Viết công thức toán học bằng LaTeX ($x^2$ hoặc $$x^2$$) và không chèn link ảnh."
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

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7860)
