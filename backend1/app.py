from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

dadosUsuarios = [
    { 
        "nome": "Max verstappen",
    },
     { 
        "nome": "charlies leclerc",
    },
     { 
        "nome": "lando norris",
    }
]

@app.route("/")
def home():
    return jsonify({
    "service": "backend1",
    "description": "Essa é uma aplicação de servisos de usuario",
    "status": "ok"
    })
@app.route("/health")
def health():
    return jsonify({
        "description": "conferindo a integridade da aplicação",
        "status": "up"})

@app.route("/usuarios")
def usuarios():
    return jsonify(dadosUsuarios)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)