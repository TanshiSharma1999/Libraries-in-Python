import mysql.connector

mydb=mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="Tanshi@123"
)

cur=mydb.cursor()
cur.execute("CREATE DATABASE mera_database")
print("DONE")
#CRUD operation
#CRUD=CREATE, READ, UPDATE and DELETE
