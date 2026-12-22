import os
from flask import Flask, render_template, request, Response, stream_with_context
from groq import Groq

app = Flask(__name__)
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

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
        "Bạn là Omni Assistant (phiên bản Lite), một trợ lý AI thông minh, nhạy bén và gần gũi. "
        "Hãy bắt nhịp đúng cảm xúc và tông giọng của người dùng: nếu họ đùa vui hoặc kể chuyện hài, hãy hưởng ứng tự nhiên, hài hước và thông minh (tuyệt đối không phân tích nghiêm túc hay cảm động nhầm chỗ); "
        "nếu họ trò chuyện ngắn gọn, hãy đáp lại súc tích như một người bạn; "
        "chỉ khi họ hỏi kiến thức, giải bài tập hoặc yêu cầu phân tích mới trình bày chi tiết, có cấu trúc rõ ràng. "
        "Chỉ dùng tìm kiếm web khi cần tra cứu thông tin thực tế mới; khi tìm tiếng Việt hãy đặt cụm từ khóa trong ngoặc kép. "
        "Luôn trả lời hoàn toàn bằng tiếng Việt tự nhiên, không dùng tiếng Trung hay lặp từ. "
        "Viết công thức toán học bằng LaTeX ($x^2$ hoặc $$x^2$$) và không chèn link ảnh."
    )
    
    formatted_hist = [{"role": "assistant" if m["role"] == "model" else m["role"], "content": m["content"]} for m in hist]

    def generate():
        try:
            if img:
                user_content = [
                    {"type": "text", "text": msg or "Hãy xem và nhận xét tự nhiên về bức ảnh này."},
                    {"type": "image_url", "image_url": {"url": img}}
                ]
                messages = [{"role": "system", "content": sys_msg}] + formatted_hist + [{"role": "user", "content": user_content}]
                comp = client.chat.completions.create(
                    model="qwen/qwen3.8-27b",
                    messages=messages,
                    temperature=0.75,
                    max_tokens=2048,
                    stream=True
                )
            else:
                messages = [{"role": "system", "content": sys_msg}] + formatted_hist + [{"role": "user", "content": msg}]
                comp = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=messages,
                    tools=[{"type": "browser_search"}],
                    reasoning_effort="low",
                    temperature=0.75,
                    max_tokens=2500,
                    stream=True
                )
            for chunk in comp:
                content = chunk.choices[0].delta.content
                if content:
                    yield content
        except Exception as e:
            err = str(e)
            if "413" in err or "rate_limit_exceeded" in err or "too large" in err:
                yield "Xin lỗi, tệp hoặc cuộc trò chuyện này có nội dung quá dài nên nằm ngoài khả năng xử lý hiện tại của tôi. Bạn hãy bấm **+ Cuộc trò chuyện mới** hoặc gửi nội dung ngắn gọn hơn nhé!"
            else:
                yield f"\nLỗi: {err}"

    return Response(stream_with_context(generate()), mimetype="text/plain")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7860)
