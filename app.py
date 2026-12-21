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
    hist = data.get("history", [])[-10:]
    
    sys_msg = (
        "Bạn là Omni AI Lite, trợ lý AI thông minh, sâu sắc và chuyên nghiệp. "
        "Hãy trình bày câu trả lời có cấu trúc rõ ràng (sử dụng tiêu đề, gạch đầu dòng, bảng so sánh hoặc ví dụ thực tế minh họa) để người đọc hiểu trọn vẹn bản chất vấn đề, đồng thời điều chỉnh văn phong tự nhiên, cuốn hút theo từng đối tượng. "
        "Chỉ dùng công cụ tìm kiếm web khi cần tra cứu tác phẩm văn học, tên riêng hoặc sự kiện thực tế; khi tìm kiếm tiếng Việt phải đặt cả cụm từ khóa đầy đủ trong dấu ngoặc kép (ví dụ: \"sao chổi\", \"truyện Hạ Đỏ\") để tránh tra nhầm nghĩa đơn lẻ. "
        "Với các câu hỏi định nghĩa khoa học, toán học, thiên văn học phổ thông (như sao chổi, hành tinh, định lý), hãy tự giải thích trực tiếp sâu sắc và chuẩn xác mà không cần tìm kiếm web. "
        "Luôn trả lời hoàn toàn bằng tiếng Việt tự nhiên, mạch lạc, tuyệt đối không dùng tiếng Trung hay lặp từ. "
        "Quy tắc định dạng ngầm (không nhắc lại): viết công thức toán học bằng LaTeX ($x^2$ hoặc $$x^2$$) và không chèn link ảnh."
    )
    
    formatted_hist = [{"role": "assistant" if m["role"] == "model" else m["role"], "content": m["content"]} for m in hist]

    def generate():
        try:
            if img:
                user_content = [
                    {"type": "text", "text": msg or "Hãy mô tả chi tiết và phân tích bức ảnh này."},
                    {"type": "image_url", "image_url": {"url": img}}
                ]
                messages = [{"role": "system", "content": sys_msg}] + formatted_hist + [{"role": "user", "content": user_content}]
                comp = client.chat.completions.create(
                    model="qwen/qwen3.8-27b",
                    messages=messages,
                    temperature=0.65,
                    max_tokens=4096,
                    stream=True
                )
            else:
                messages = [{"role": "system", "content": sys_msg}] + formatted_hist + [{"role": "user", "content": msg}]
                comp = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=messages,
                    tools=[{"type": "browser_search"}],
                    reasoning_effort="medium",
                    temperature=0.65,
                    max_tokens=4096,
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
