from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")  
print("mongoDB connected")
db = client["company_db"]
employees = db["employees"]
employee = {
    "name": "sairam",
    "salary": 3000,
    
}
employees.insert_one(employee)
print("Database and collection created succesfully")
print("database created")


print("read operation started")

all_employees = employees.find()

for emp in all_employees:
    print(emp)

#update operation
employees.update_one({"name": "Deepak"}, {"$set": {"salary": 30000}})
print("update operation completed")

print("delete operation started")
employees.delete_one({"name": "sairam"})
print("delete operation completed")
client.close()