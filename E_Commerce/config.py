import urllib.parse

class Config:
    # Raw credentials
    USERNAME = "admin"
    PASSWORD = "secret@1234"
    DB_NAME = "e_commerce"

    # URL-encode the credentials to handle special characters safely
    ENCODED_USER = urllib.parse.quote_plus(USERNAME)
    ENCODED_PASS = urllib.parse.quote_plus(PASSWORD)

    # Structured dictionary configuration to bypass the MongoEngine bug
    MONGODB_SETTINGS = {
        'db': DB_NAME,
        'host': '127.0.0.1',
        'port': 27017,
        'username': "admin",       # Pass raw string here; MongoEngine handles encoding
        'password': "secret@1234",       # Pass raw string here
        'authentication_source': 'admin' # Explicitly declares where credentials live
    }

    # Fallback URI string for your raw pymongo scripts
    MONGO_URI = f"mongodb://{ENCODED_USER}:{ENCODED_PASS}@127.0.0.1:27017/{DB_NAME}?authSource=admin"