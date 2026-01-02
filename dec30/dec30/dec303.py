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
query="update users set password=%s where username=%s"
val=("'bharathi'",'"bharathi"')
mycursor.execute(query,val)
mydb.commit()
print(mycursor.rowcount,"records updated")