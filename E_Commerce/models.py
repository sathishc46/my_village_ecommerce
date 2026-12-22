from bson.objectid import ObjectId

from flask_mongoengine import MongoEngine
from datetime import datetime

db = MongoEngine()

class User(db.Document):
    meta = {"collection": "users"}
    username = db.StringField(required=True, unique=True, max_length=50)
    email = db.EmailField(required=True, unique=True)
    password = db.StringField(required=True)
    age = db.IntField(min_value=18)
    is_active = db.BooleanField(default=True)
    roles = db.ListField( default=['user'])
    created_at = db.DateTimeField(default=datetime.utcnow)


