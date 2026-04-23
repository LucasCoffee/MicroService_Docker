from flask import Flask, jsonify
from flask_cors import CORS
app = Flask(__name__)
CORS(app)
@app.route("/")
def home():
    return jsonify({
    "service": "backend5",
    "description": "Essa á uma aplicação para gerencias os relatórios",
    "status": "ok"
    })
@app.route("/health")
def health():
    return jsonify({
        "description": "conferindo a integridade da aplicação",
        "status": "up"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)