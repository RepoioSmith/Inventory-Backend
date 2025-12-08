from pymongo import MongoClient
import os

class Database:
    client : MongoClient = None
    db = None

    @staticmethod
    def initialize():
        mongo_uri=os.getenv("MONGO_URI", "mongodb://localhost:27017")
        if not mongo_uri:
            raise ValueError("MONGO_URI environment variable is not set")
        
        Database.client = MongoClient(mongo_uri)
        Database.db = Database.client.get_default_database()

db = Database

