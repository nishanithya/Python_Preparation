import mysql.connector
mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Anna@3124",
    database="pda",
    port=3306,
)
#cursor
mycursor=mydb.cursor() #to exceute queries
# mycursor.execute("select * from users")
# query="select username,password from users where username like 'j%'"
query="select * from users where username=%s"
val=("anna",)
mycursor.execute(query,val)
res=mycursor.fetchall()
print (res)