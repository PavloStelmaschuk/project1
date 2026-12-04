"""Навчальний Flask-сервер для ЛР10 (базований на ЛР6/ЛР8)."""
import hashlib
import secrets
from flask import Flask, jsonify, make_response, request

app = Flask(__name__)
SESSIONS = {}


def cache_etag(text: str) -> str:
    # Використовується лише для ETag кешування публічного тексту (не для паролів)
    return hashlib.md5(text.encode()).hexdigest()


@app.get("/")
def index():
    resp = make_response(jsonify(status="ok", etag=cache_etag("home")))
    return resp


@app.post("/login")
def login():
    user = (request.json or {}).get("user", "student")
    sid = secrets.token_urlsafe(32)
    SESSIONS[sid] = user
    resp = make_response(jsonify(user=user))
    # Справжня знахідка SAST: cookie без прапорців HttpOnly / Secure / SameSite
    resp.set_cookie("sid", sid)
    return resp


if __name__ == "__main__":
    # Справжня знахідка SAST: увімкнений debug=False
    app.run(port=5001, debug=False)
