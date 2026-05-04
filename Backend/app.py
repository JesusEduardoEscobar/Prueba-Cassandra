from flask import Flask, request, jsonify
from flask_cors import CORS
from astrapy import DataAPIClient
import os
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)
CORS(app)

TOKEN = os.getenv("TOKEN", "False")
API_ENDPOINT = os.getenv("API_ENDPOINT", "False")

client = DataAPIClient(TOKEN)
db = client.get_database_by_api_endpoint(API_ENDPOINT)
collection = db.get_collection("users")

@app.route("/")
def home():
    return jsonify({"meesage": "Servidor activo"})

@app.route("/users", methods=["GET"])
def get_users():
    usuarios = list(collection.find({}))
    for u in usuarios:
        u["_id"] = str(u["_id"])
    return jsonify(usuarios)

@app.route("/users", methods=["POST"])
def create_user():
    data = request.json
    nombre = data.get("name")
    email = data.get("email")
    if not nombre or not email:
        return jsonify({"error": "Nombre y email son requeridos"}), 400

    resultado = collection.insert_one({"name": nombre, "email": email})
    return jsonify({"mensaje": "Usuario creado", "id": str(resultado.inserted_id)}), 201

if __name__ == "__main__":
    app.run(debug=True)