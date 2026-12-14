import mysql.connector

mydb=mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="Tanshi@123",
    database="mera_database"
)

cur=mydb.cursor()
s="UPDATE employee SET name ='Sam' WHERE emp_id=1004"
cur.execute(s)
mydb.commit()
print("Updated!")
cur.close()
mydb.close()