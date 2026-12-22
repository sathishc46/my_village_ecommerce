from pymongo import MongoClient
from config import Config

try:
    client = MongoClient(Config.MONGO_URI)
    db = client["e_commerce"]
    client.admin.command("ping")
    print("MongoDB connected successfully")
except Exception as e:
    print("Failed to connect", e)

