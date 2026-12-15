import mysql.connector 

mydb=mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="Tanshi@123",
    database="mera_database"
)

cur=mydb.cursor()

sql="INSERT INTO employee(emp_id,name) VALUES (%s,%s)"
employees=[(1001,"Anita"),(1002,"Jessica"),(1003,"Ravi"),(1004,"Saurav"),(1005,"Thomas"),(1006,"Terry"),(1007,"Williams"),(1008,"Aurthor"),(1009,"Aurora")]
cur.executemany(sql,employees)
mydb.commit()
print("Done!")
