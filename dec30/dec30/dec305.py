#postgres connection
#pip install psycopg2
import psycopg2
mydb=psycopg2.connect(
    host='localhost',
    user='postgres',
    password='admin',
    database='postgres',
    port=5432
)
mycursor=mydb.cursor()

query="update people set email=%s where id=%s returning id"
val=("poorani@gmail.com",1)
mycursor.execute(query,val)
mydb.commit()
updateId=mycursor.fetchone()[0]
print("updated id: ",updateId)

#write query to insert records of 5 person