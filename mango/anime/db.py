from pymongo import MongoClient
client = MongoClient("mongodb://localhost:27017/")

db = client['anime_db']
anime_collection = db['anime']
