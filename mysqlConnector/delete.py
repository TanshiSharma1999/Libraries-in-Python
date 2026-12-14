import mysql.connector

mydb=mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="Tanshi@123",
    database="mera_database"
)

cur=mydb.cursor()
s="DELETE FROM employee WHERE emp_id=1008"
cur.execute(s)
mydb.commit()
print("DELETED!")
cur.close()
mydb.close()