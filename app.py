import os
import json
import time
import urllib.request
import urllib.error
from datetime import datetime
from flask import Flask, render_template, request, Response, jsonify

app = Flask(__name__)

API_KEY = os.environ.get("GEMINI_API_KEY", "").strip()import os
import json
import time
import urllib.request
import urllib.error
from datetime import datetime
from flask import Flask, render_template, request, Response, jsonify

app = Flask(__name__)

API_KEY = os.environ.get("GEMINI_API_KEY", "").strip()
CF_ACC = os.environ.get("CF_ACCOUNT_ID", "").strip()
CF_TOK = os.environ.get("CF_API_TOKEN", "").strip()

G_HOST = "https://generativelanguage." + "googleapis.com"
G_BASE = G_HOST + "/v1beta/models/"
CF_HOST = "https://api." + "cloudflare.com"

MODELS = [
    "gemini-3.5-flash-lite",
    "gemini-3.5-flash",
    "gemini-3.0-flash"
]

def get_system_prompt():
    now = datetime.now().strftime("%d/%m/%Y %H:%M")
    return (
        f"Bạn là Omni, một trợ lý AI thông minh, thân thiện, "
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

    def generate():
        for model in MODELS:
            url = f"{G_BASE}{model}:streamGenerateContent?alt=sse&key={API_KEY}"
            cur_contents = list(contents)
            full_reply = ""
            finished = False

            for _attempt in range(3):
                payload = json.dumps({
                    "system_instruction": {"parts": [{"text": get_system_prompt()}]},
                    "contents": cur_contents,
                    "generationConfig": {
                        "temperature": 0.7,
                        "maxOutputTokens": 8192
                    }
                }).encode("utf-8")

                req = urllib.request.Request(
                    url,
                    data=payload,
                    headers={"Content-Type": "application/json"},
                    method="POST"
                )
                try:
                    with urllib.request.urlopen(req, timeout=90) as resp:
                        for raw_line in resp:
                            line = raw_line.decode("utf-8", errors="ignore").strip()
                            if not line or not line.startswith("data:"):
                                continue
                            chunk_str = line[5:].strip()
                            if chunk_str == "[DONE]":
                                finished = True
                                break
                            try:
                                chunk = json.loads(chunk_str)
                                cand = chunk.get("candidates", [{}])[0]
                                parts = cand.get("content", {}).get("parts", [])
                                for p in parts:
                                    txt = p.get("text", "")
                                    if txt:
                                        full_reply += txt
                                        yield txt
                                if cand.get("finishReason") in ("STOP", "MAX_TOKENS", "SAFETY"):
                                    finished = True
                            except Exception:
                                continue

                    if finished and full_reply:
                        return
                    if full_reply and not finished:
                        cur_contents = list(contents) + [
                            {"role": "model", "parts": [{"text": full_reply}]},
                            {"role": "user", "parts": [{"text": "Hãy viết tiếp tục ngay từ chỗ vừa dừng, không lặp lại phần đã viết."}]}
                        ]
                        continue
                    break

                except urllib.error.HTTPError as e:
                    err_detail = e.read().decode("utf-8", errors="ignore")
                    if e.code in (429, 503):
                        time.sleep(0.5)
                        break
                    yield f"\n\nLỗi API ({e.code}): {err_detail or e.reason}"
                    return
                except Exception as e:
                    if full_reply:
                        cur_contents = list(contents) + [
                            {"role": "model", "parts": [{"text": full_reply}]},
                            {"role": "user", "parts": [{"text": "Hãy viết tiếp tục ngay từ chỗ vừa dừng."}]}
                        ]
                        continue
                    yield f"\n\nLỗi kết nối luồng: {e}"
                    return

        yield "Tất cả các model đang tạm bận, bạn thử lại sau vài giây nhé!"

    return Response(
        generate(),
        mimetype="text/plain; charset=utf-8",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no"
        }
    )

@app.route("/generate-image", methods=["POST"])
def generate_image():
    if not API_KEY:
        return jsonify({"error": "Chưa cấu hình GEMINI_API_KEY."})

    data = request.get_json(silent=True) or {}
    prompt = (data.get("prompt") or "").strip()
    if not prompt:
        return jsonify({"error": "Vui lòng nhập mô tả bức ảnh."})

    en_prompt = prompt
    sys_art = (
        "You are an expert AI art director. Translate the user's Vietnamese image request into "
        "a vivid, detailed English prompt for FLUX.1 (50-80 words). Enhance lighting, composition, "
        "and textures while staying 100% faithful to the subject. Return ONLY the English prompt."
    )
    for m in MODELS:
        try:
            trans_payload = json.dumps({
                "system_instruction": {"parts": [{"text": sys_art}]},
                "contents": [{"role": "user", "parts": [{"text": prompt}]}],
                "generationConfig": {"temperature": 0.7}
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

    if CF_ACC and CF_TOK:
        try:
            cf_url = f"{CF_HOST}/client/v4/accounts/{CF_ACC}/ai/run/@cf/black-forest-labs/flux-1-schnell"
            cf_payload = json.dumps({"prompt": en_prompt, "steps": 6}).encode("utf-8")
            cf_req = urllib.request.Request(
                cf_url,
                data=cf_payload,
                headers={
                    "Authorization": f"Bearer {CF_TOK}",
                    "Content-Type": "application/json"
                },
                method="POST"
            )
            with urllib.request.urlopen(cf_req, timeout=30) as resp:
                cf_res = json.loads(resp.read().decode("utf-8"))
                b64 = cf_res.get("result", {}).get("image")
                if b64:
                    return jsonify({
                        "image_data": f"data:image/jpeg;base64,{b64}",
                        "en_prompt": en_prompt
                    })
        except urllib.error.HTTPError as e:
            err_msg = e.read().decode("utf-8", errors="ignore")
            return jsonify({"error": f"Lỗi Cloudflare AI ({e.code}): {err_msg or e.reason}"})
        except Exception as e:
            return jsonify({"error": f"Lỗi kết nối Cloudflare AI: {e}"})

    return jsonify({"en_prompt": en_prompt})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

CF_ACC = os.environ.get("CF_ACCOUNT_ID", "").strip()
CF_TOK = os.environ.get("CF_API_TOKEN", "").strip()

G_HOST = "https://generativelanguage." + "googleapis.com"
G_BASE = G_HOST + "/v1beta/models/"
CF_HOST = "https://api." + "cloudflare.com"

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
    sys_art = (
        "You are an expert AI art director. Translate the user's Vietnamese image request into "
        "a vivid, detailed English prompt for FLUX.1 (50-80 words). Enhance lighting, composition, "
        "and textures while staying 100% faithful to the subject. Return ONLY the English prompt."
    )
    for m in MODELS:
        try:
            trans_payload = json.dumps({
                "system_instruction": {"parts": [{"text": sys_art}]},
                "contents": [{"role": "user", "parts": [{"text": prompt}]}],
                "generationConfig": {"temperature": 0.7}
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

    if CF_ACC and CF_TOK:
        try:
            cf_url = f"{CF_HOST}/client/v4/accounts/{CF_ACC}/ai/run/@cf/black-forest-labs/flux-1-schnell"
            cf_payload = json.dumps({"prompt": en_prompt, "steps": 6}).encode("utf-8")
            cf_req = urllib.request.Request(
                cf_url,
                data=cf_payload,
                headers={
                    "Authorization": f"Bearer {CF_TOK}",
                    "Content-Type": "application/json"
                },
                method="POST"
            )
            with urllib.request.urlopen(cf_req, timeout=30) as resp:
                cf_res = json.loads(resp.read().decode("utf-8"))
                b64 = cf_res.get("result", {}).get("image")
                if b64:
                    return jsonify({
                        "image_data": f"data:image/jpeg;base64,{b64}",
                        "en_prompt": en_prompt
                    })
        except urllib.error.HTTPError as e:
            err_msg = e.read().decode("utf-8", errors="ignore")
            return jsonify({"error": f"Lỗi Cloudflare AI ({e.code}): {err_msg or e.reason}"})
        except Exception as e:
            return jsonify({"error": f"Lỗi kết nối Cloudflare AI: {e}"})

    return jsonify({"en_prompt": en_prompt})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
