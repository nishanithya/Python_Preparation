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
val=[]
with open("data.txt","r")as f:
    for line in f:
        username,password=line.strip().split(",")
        val.append((username,password))


print(val)
query="insert into users(username,password) values(%s,%s)"

# number=int(input("enter the number of users"))
# for x in range(0,number):
#     val=(int(input("ID")),input("users"),input("password"))
mycursor.executemany(query,val)
mydb.commit()
print(mycursor.rowcount,"record inserted")