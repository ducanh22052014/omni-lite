import os
import json
import time
import urllib.request
import urllib.error
from datetime import datetime
from flask import Flask, render_template, request, Response, jsonify

app = Flask(__name__)

API_KEY = os.environ.get("GEMINI_API_KEY", "").strip()
G_HOST = "https://generativelanguage." + "googleapis.com"
G_BASE = G_HOST + "/v1beta/models/"
MODELS = [
    "gemini-3.5-flash-lite",
    "gemini-3.5-flash",
    "gemini-3.0-flash"
]

def get_system_prompt():
    now = datetime.now().strftime("%d/%m/%Y %H:%M")
    return (
        f"Bạn là Omni Assistant (phiên bản Alpha), một trợ lý AI thông minh, thân thiện, "
        f"nhiệt tình và trả lời bằng tiếng Việt tự nhiên, rõ ràng. "
        f"Thời gian hiện tại là {now}. "
        f"Hãy sử dụng Markdown đẹp mắt (tiêu đề ###, in đậm **, danh sách gạch đầu dòng) "
        f"và định dạng công thức toán học bằng LaTeX ($...$ hoặc $$...$$) khi cần thiết."
    )

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    if not API_KEY:
        return Response("Lỗi: Chưa cấu hình GEMINI_API_KEY trên Render.", mimetype="text/plain")

    data = request.get_json(silent=True) or {}
    msg = (data.get("msg") or "").strip()
    img_b64 = (data.get("img") or "").strip()
    history = data.get("history") or []

    contents = []
    for item in history[-12:]:
        role = "user" if item.get("role") == "user" else "model"
        text = (item.get("content") or "").strip()
        if text:
            contents.append({"role": role, "parts": [{"text": text}]})

    user_parts = []
    if img_b64 and "," in img_b64:
        header, encoded = img_b64.split(",", 1)
        mime = header.split(";")[0].replace("data:", "") or "image/jpeg"
        user_parts.append({"inline_data": {"mime_type": mime, "data": encoded}})

    if msg:
        user_parts.append({"text": msg})
    elif user_parts:
        user_parts.append({"text": "Hãy phân tích hình ảnh này."})

    contents.append({"role": "user", "parts": user_parts})

    payload = json.dumps({
        "system_instruction": {"parts": [{"text": get_system_prompt()}]},
        "contents": contents,
        "generationConfig": {
            "temperature": 0.7,
            "maxOutputTokens": 8192
        }
    }).encode("utf-8")

    def generate():
        for model in MODELS:
            url = f"{G_BASE}{model}:streamGenerateContent?alt=sse&key={API_KEY}"
            req = urllib.request.Request(
                url,
                data=payload,
                headers={"Content-Type": "application/json"},
                method="POST"
            )
            try:
                with urllib.request.urlopen(req, timeout=60) as resp:
                    for raw_line in resp:
                        line = raw_line.decode("utf-8", errors="ignore").strip()
                        if not line.startswith("data:"):
                            continue
                        chunk_str = line[5:].strip()
                        if not chunk_str or chunk_str == "[DONE]":
                            continue
                        try:
                            chunk = json.loads(chunk_str)
                            parts = (
                                chunk.get("candidates", [{}])[0]
                                .get("content", {})
                                .get("parts", [])
                            )
                            for p in parts:
                                if "text" in p:
                                    yield p["text"]
                        except Exception:
                            continue
                    return
            except urllib.error.HTTPError as e:
                err_detail = e.read().decode("utf-8", errors="ignore")
                if e.code in (429, 503):
                    time.sleep(0.5)
                    continue
                yield f"Lỗi API ({e.code}): {err_detail or e.reason}"
                return
            except Exception as e:
                yield f"Lỗi kết nối máy chủ: {e}"
                return
        yield "Tất cả các model đang tạm bận (429/503), bạn thử lại sau vài giây nhé!"

    return Response(generate(), mimetype="text/plain; charset=utf-8")

@app.route("/generate-image", methods=["POST"])
def generate_image():
    if not API_KEY:
        return jsonify({"error": "Chưa cấu hình GEMINI_API_KEY."})

    data = request.get_json(silent=True) or {}
    prompt = (data.get("prompt") or "").strip()
    if not prompt:
        return jsonify({"error": "Vui lòng nhập mô tả bức ảnh."})

    en_prompt = prompt
    for m in MODELS:
        try:
            trans_payload = json.dumps({
                "contents": [{
                    "role": "user",
                    "parts": [{
                        "text": (
                            "Translate this Vietnamese image description into a clear, detailed English "
                            "prompt for an AI image generator (max 50 words, return ONLY the English text): "
                            f"{prompt}"
                        )
                    }]
                }]
            }).encode("utf-8")
            req = urllib.request.Request(
                f"{G_BASE}{m}:generateContent?key={API_KEY}",
                data=trans_payload,
                headers={"Content-Type": "application/json"},
                method="POST"
            )
            with urllib.request.urlopen(req, timeout=20) as resp:
                res = json.loads(resp.read().decode("utf-8"))
                txt = (
                    res.get("candidates", [{}])[0]
                    .get("content", {})
                    .get("parts", [{}])[0]
                    .get("text", "")
                    .strip()
                )
                if txt:
                    en_prompt = txt
                    break
        except Exception:
            continue

    try:
        img_payload = json.dumps({
            "instances": [{"prompt": en_prompt}],
            "parameters": {"sampleCount": 1, "aspectRatio": "4:3"}
        }).encode("utf-8")
        img_req = urllib.request.Request(
            f"{G_BASE}imagen-3.0-generate-002:predict?key={API_KEY}",
            data=img_payload,
            headers={"Content-Type": "application/json"},
            method="POST"
        )
        with urllib.request.urlopen(img_req, timeout=30) as resp:
            img_res = json.loads(resp.read().decode("utf-8"))
            b64 = img_res.get("predictions", [{}])[0].get("bytesBase64Encoded")
            if b64:
                return jsonify({
                    "image_data": f"data:image/jpeg;base64,{b64}",
                    "en_prompt": en_prompt
                })
    except Exception:
        pass

    return jsonify({"en_prompt": en_prompt})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
