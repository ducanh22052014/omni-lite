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
        "Bạn là Omni AI Lite, trợ lý AI thông minh, gọn nhẹ và chuyên nghiệp. "
        "Chỉ dùng công cụ tìm kiếm khi cần tra cứu tác phẩm văn học, tên riêng hoặc sự kiện thực tế; khi tìm kiếm tiếng Việt phải đặt cả cụm từ khóa đầy đủ trong dấu ngoặc kép (ví dụ: \"sao chổi\", \"truyện Hạ Đỏ\") để tránh tra nhầm nghĩa đơn lẻ. "
        "Với các câu hỏi định nghĩa khoa học, toán học, thiên văn học phổ thông (như sao chổi, hành tinh, định lý), hãy tự trả lời trực tiếp bằng kiến thức chuẩn xác mà không cần tìm kiếm web. "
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
