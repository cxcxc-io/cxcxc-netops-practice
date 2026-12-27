"""課程網站。學生不用修改這支程式。"""
import html, json, os, sys, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import boto3
from botocore.config import Config

PORT = int(os.environ.get("PORT", "8080"))
VERSION = os.environ.get("APP_VERSION", "dev")
BUCKET = os.environ.get("PHOTO_BUCKET", "")
PHOTO = os.environ.get("PHOTO_KEY", "photos/course.jpg")
REGION = os.environ.get("AWS_REGION") or None
COURSE = json.load(open(os.path.join(os.path.dirname(__file__), "..", "data", "course.json"), encoding="utf-8"))


def photo():
    s3 = boto3.client("s3", region_name=REGION, config=Config(connect_timeout=3, read_timeout=5, retries={"max_attempts": 1}))
    return s3.get_object(Bucket=BUCKET, Key=PHOTO)["Body"].read()


def home():
    e = {k: html.escape(str(v)) for k, v in COURSE.items()}
    return f"""<!DOCTYPE html><html lang="zh-Hant"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e['title']}</title><style>body{{font-family:system-ui,"Noto Sans TC",sans-serif;max-width:640px;margin:0 auto;padding:24px 16px;color:#17303a}}
img{{width:100%;border-radius:10px;background:#d5e0e4;min-height:160px}}.notice{{background:#e3f3f3;padding:10px 14px;border-radius:8px}}small{{color:#58767d}}</style>
<h1>{e['title']}</h1><p class="notice">{e['notice']}</p><img src="/{html.escape(PHOTO)}" alt="課程照片">
<p>上課時間：{e['date']}</p><p>上課地點：{e['place']}</p><small>版本 {html.escape(VERSION)}</small></html>"""


class Handler(BaseHTTPRequestHandler):
    def reply(self, code, kind, body):
        self.send_response(code)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/":
            self.reply(200, "text/html; charset=utf-8", home().encode())
        elif path == "/healthz":
            self.reply(200, "text/plain", b"ok")
        elif path == "/version":
            self.reply(200, "text/plain", VERSION.encode())
        elif path == "/" + PHOTO:
            try:
                self.reply(200, "image/jpeg", photo())
            except Exception as e:
                print(json.dumps({"level": "error", "message": f"photo: {type(e).__name__}"}), file=sys.stderr, flush=True)
                self.reply(502, "text/plain", b"photo unavailable")
        else:
            self.reply(404, "text/plain", b"not found")

    def log_request(self, code="-", size="-"):
        """每個請求印一行 JSON，方便 CloudWatch 計算次數。"""
        if self.path != "/healthz":
            print(json.dumps({"time": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "method": self.command, "path": self.path, "status": int(code)}), flush=True)


if __name__ == "__main__":
    ThreadingHTTPServer(("", PORT), Handler).serve_forever()
