from flask import Flask, jsonify, request
from flask_pymongo import PyMongo
from config import Config
from json import JSONEncoder
import urllib.parse
from models import User, db
from pymongo import MongoClient
import json



def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    return app

app = create_app()
#username = "admin"
#password = "secret@1234"

#encoded_username = urllib.parse.quote_plus(username)
#encoded_password = urllib.parse.quote_plus(password)


#app.config['MONGODB_SETTINGS'] = {
#    'db': 'e_commerce',
#    'host': f"mongodb://{encoded_username}:{encoded_password}@127.0.0.1:27017/e_commerce"
#}
#MONGO_URI = f"mongodb://{encoded_username}:{encoded_password}@127.0.0.1:27017/e_commerce?authSource=admin"
#client = MongoClient(MONGO_URI)
# Bind MongoEngine to the configured Flask application
#db.init_app(app)


@app.route('/')
def home():
    return "Hello, World!"


@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()
    try:
        # Create and save a new document using the schema model
        new_user = User(
            username=data.get('username'),
            email=data.get('email'),
            password=data.get('password'), # In production, always hash this!
            age=data.get('age')
        )
        new_user.save()
        return jsonify({"message": "User created successfully!", "id": str(new_user.id)}), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 400
@app.route('/users', methods=['GET'])
def get_users():
    # Query all users from the collection using the schema
    users_queryset = User.objects()
    users_json_string = users_queryset.to_json()
    users_list = json.loads(users_json_string)
    return jsonify(users_list), 200


if __name__ == "__main__":

    app.run(debug=True, port=5000)



