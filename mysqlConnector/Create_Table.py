import mysql.connector

mydb=mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="Tanshi@123",
    database="mera_database"
)

cur=mydb.cursor()

sql="CREATE TABLE employee(emp_id INT,name VARCHAR(50))"
cur.execute(sql)
print("DONE!")

