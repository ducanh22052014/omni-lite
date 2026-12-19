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
    data = request.get_json(silent=True) or {}
    msg = data.get("msg", "").strip()
    if not msg:
        return Response("Vui lòng nhập nội dung.", status=400, mimetype="text/plain")

    hist = data.get("history", [])[-20:]
sys_msg = (
        "Bạn là Omni AI, trợ lý AI thông minh, gọn nhẹ và chuyên nghiệp. "
        "Hãy sử dụng công cụ tìm kiếm web khi cần kiểm chứng thông tin thực tế, tác phẩm văn học, sự kiện hoặc kiến thức mới để trả lời chính xác tuyệt đối. "
        "Nếu câu hỏi của người dùng chưa rõ nghĩa hoặc có thể hiểu theo nhiều cách (ví dụ từ đồng âm, viết tắt), hãy hỏi lại để làm rõ thay vì tự suy diễn sai. "
        "Quy tắc định dạng ngầm (không nhắc lại): viết công thức toán học bằng LaTeX ($x^2$ hoặc $$x^2$$) và không chèn link ảnh."
    )
    
    formatted_hist = [{"role": "assistant" if m["role"] == "model" else m["role"], "content": m["content"]} for m in hist]
    messages = [{"role": "system", "content": sys_msg}] + formatted_hist + [{"role": "user", "content": msg}]

    def generate():
        try:
            comp = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=messages,
                tools=[{"type": "browser_search"}],
                reasoning_effort="low",
                temperature=0.3,
                max_tokens=4096,
                stream=True
            )
            for chunk in comp:
                if chunk.choices and chunk.choices[0].delta.content:
                    yield chunk.choices[0].delta.content
        except Exception as e:
            yield f"\nLỗi: {str(e)}"

    return Response(
        stream_with_context(generate()),
        mimetype="text/plain",
        headers={"X-Accel-Buffering": "no", "Cache-Control": "no-cache"}
    )

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 7860))
    app.run(host="0.0.0.0", port=port)
