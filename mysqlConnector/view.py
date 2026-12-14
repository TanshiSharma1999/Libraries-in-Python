import mysql.connector

mydb=mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="Tanshi@123",
    database="mera_database"
)

cur=mydb.cursor()

sql="SELECT * FROM employee"
cur.execute(sql)
result=cur.fetchall()#accesses all values from db
for rec in result:
    print(rec)
    