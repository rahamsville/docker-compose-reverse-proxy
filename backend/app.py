from flask import Flask, jsonify
import socket

app = Flask(__name__)

@app.route("/api/health")
def health():
    return jsonify({
        "status": "healthy",
        "container_hostname": socket.gethostname(),
        "service": "backend-api"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
