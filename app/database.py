from pymongo import MongoClient

# 🔥 hardcode (for now, we fix env later)
MONGO_URI = "mongodb+srv://shekhawatrituraj570_db_user:ritu1234@cluster0.fkdbxxv.mongodb.net/gigdb"

client = MongoClient(MONGO_URI)
db = client["gigdb"]