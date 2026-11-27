from flask import Flask, jsonify
from datetime import datetime, timezone

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "application": "Arth DevOps Automation",
        "version": "1.0.0",
        "status": "running"
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }), 200

@app.route("/api/status")
def status():
    return jsonify({
        "service": "Arth API",
        "status": "operational"
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
