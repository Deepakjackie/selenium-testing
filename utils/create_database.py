import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root"
)

cursor = conn.cursor()

query = "CREATE DATABASE saucedemodb"

cursor.execute(query)

print("database created")

conn.close()