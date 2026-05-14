from pymongo import MongoClient 
def get_login_data():
   client = MongoClient("mongodb://localhost:27017/")
   db = client["saucedemodb"]
   collection = db["login_users"]

   user = collection.find_one()
   client.close()

   return  user["username"], user["password"]