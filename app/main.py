"""Ứng dụng mẫu cho lab CI/CD: một API nhỏ viết bằng FastAPI."""
import os
import socket

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

# Đổi dòng này ở các bài lab để thấy phiên bản mới được deploy.
MESSAGE = "Xin chào CI/CD!"

app = FastAPI(title="cicd-demo")


def app_version() -> str:
    # Helm truyền tag của image vào biến môi trường APP_VERSION.
    return os.getenv("APP_VERSION", "dev")


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return f"""<!doctype html>
<html lang="vi">
<head><meta charset="utf-8"><title>cicd-demo</title></head>
<body style="font-family: sans-serif; text-align: center; margin-top: 15vh">
  <h1>{MESSAGE}</h1>
  <p>Phiên bản: <b>{app_version()}</b></p>
  <p>Pod: <code>{socket.gethostname()}</code></p>
</body>
</html>"""


@app.get("/healthz")
def healthz() -> dict:
    return {"status": "ok"}


@app.get("/api/info")
def info() -> dict:
    return {"message": MESSAGE, "version": app_version(), "pod": socket.gethostname()}


@app.get("/api/add")
def add(a: int, b: int) -> dict:
    return {"a": a, "b": b, "result": a + b}
