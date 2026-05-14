import mysql.connector



conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="ecommerce"
)
print("Connection successful!")

conn.close()