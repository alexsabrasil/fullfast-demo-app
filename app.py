import os
from flask import Flask, jsonify, render_template

app = Flask(__name__)

APP_VERSION = "1.0.0"


def get_status():
    return {
        "status": "online",
        "version": APP_VERSION,
        "infrastructure": os.getenv("APP_RUNTIME", "Local"),
        "environment": os.getenv("APP_ENV", "development"),
        "secret_configured": bool(os.getenv("DEMO_SECRET"))
    }


@app.get("/")
def index():
    return render_template("index.html", info=get_status())


@app.get("/health")
def health():
    return jsonify(status="healthy"), 200


@app.get("/api/version")
def version():
    return jsonify(version=APP_VERSION)


@app.get("/api/status")
def status():
    return jsonify(get_status())


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000, debug=False)

