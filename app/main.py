import os
import socket 
import time

from flask import Flask, jsonify

app = Flask(__name__)
app.json.ensure_ascii = False

START_TIME = time.time()

APP_NAME =os.getenv("APP_NAME", "flask-status-app")
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
APP_ENV = os.getenv("APP_ENV", "local")


@app.route("/")
def index():
    return jsonify(
        message=f"четам! it is {APP_NAME}",
        version=APP_VERSION,
        environment=APP_ENV,
    )


@app.route("/health")
def health():
    return jsonify(
        status="ok",
        uptime_seconds=round(time.time() - START_TIME, 1),
        hostname=socket.gethostname(),
    ), 200

@app.route("/info")
def info():
    return jsonify(app_name=APP_NAME, version=APP_VERSION, environment=APP_ENV)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)