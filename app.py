import os, base64
from flask import Flask, render_template, request, Response, stream_with_context
from google import genai
from google.genai import types

app = Flask(__name__)
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

SYS_MSG = (
    "Bạn là Omni Assistant (phiên bản Lite), trợ lý AI thông minh, nhạy bén và gần gũi. "
    "Hãy bắt nhịp đúng tông giọng người dùng: trò chuyện đời thường thì súc tích, tự nhiên; "
    "khi hỏi kiến thức hoặc bài tập mới trình bày chi tiết, rõ ràng. "
    "Luôn trả lời bằng tiếng Việt tự nhiên, viết công thức toán bằng LaTeX ($x^2$ hoặc $$x^2$$)."
)

@app.route("/")
def home():
    return render_template("index.html")
def generate():
        try:
            host = "https://generativelanguage." + "googleapis.com"
            path = "/v1beta/models/gemini-2.5-flash:streamGenerateContent?alt=sse&key=" + API_KEY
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
