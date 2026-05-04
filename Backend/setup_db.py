import os
from dotenv import load_dotenv
from astrapy import DataAPIClient

load_dotenv()

TOKEN = os.getenv("TOKEN", "False")
API_ENDPOINT = os.getenv("API_ENDPOINT", "False")

client = DataAPIClient(TOKEN)
db = client.get_database_by_api_endpoint(API_ENDPOINT)

collection = db.create_collection("users")
print("Si se creo")

collection.insert_one({"name": "Carlos", "email": "carlos@mail.com"})
collection.insert_one({"name": "Ana", "email": "ana@mail.com"})
collection.insert_one({"name": "Luis", "email": "luis@mail.com"})
print("Si se insertaron")

resultado = collection.find_one({"name": "Carlos"})
print("Consulta:", resultado)