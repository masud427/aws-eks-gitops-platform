from flask import Flask, jsonify
import socket

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Taskflow API Version 2",
        "hostname": socket.gethostname()
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@app.route("/tasks")
def tasks():
    return jsonify([
        {"id": 1, "task": "Learn AWS EKS"},
        {"id": 2, "task": "Deploy with Argo CD"},
        {"id": 3, "task": "Monitor with Prometheus"}
    ])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
