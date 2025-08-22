
from flask import Flask, jsonify, request
import os
app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from Flask CI/CD demo! Version: " + os.getenv("APP_VERSION", "dev")

@app.route("/healthz")
def health():
    return jsonify(status="ok")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
