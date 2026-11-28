import os
import json
from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__, static_folder="static", static_url_path="")
CORS(app)

# Cargar datos de tarija.json
def cargar_datos():
    ruta = os.path.join(os.path.dirname(__file__), "tarija.json")
    with open(ruta, "r", encoding="utf-8") as f:
        return json.load(f)

DATOS = cargar_datos()

@app.route("/")
def index():
    return send_from_directory(app.static_folder, "index.html")

@app.route("/api/datos")
def api_datos():
    return jsonify(DATOS)

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
