import mysql.connector
import pickle
mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Anna@3124",
    database="pda",
    port=3306,
)
#cursor
mycursor=mydb.cursor() #to exceute queries
query="delete from users where  username=%s and password=%s"
val=[]
with open("data.txt","r") as f:
    for line in f:
        username,password=line.strip().split(",")
        val.append((username,password))
print(val)
mycursor.executemany(query,val)
mydb.commit()
print(mycursor.rowcount,"records updated")