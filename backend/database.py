from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client["jarvis_study"]

users_collection = db["users"]
questions_collection = db["questions"]
submissions_collection = db["submissions"]