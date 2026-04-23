from flask import Flask, jsonify
from flask_cors import CORS
import os

USER_DB = os.getenv(USER_DB, "felipe_massa")
app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return jsonify({
    "service": "backend3",
    "description": "Essa é uma aplicação de serviços de pedidos",
    "status": "ok"
    })
@app.route("/health")
def health():
    return jsonify({
        "description": "conferindo a integridade da aplicação",
        "status": "up"})
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)