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
#write query to insert records of 5 person
query="insert into people (id,name,email) values(%s,%s,%s)"
val=[(6,'wifi','wifisophie@gmail.com'),
     (7,'sophie','sophie@gmail.com')]
mycursor.executemany(query,val)
mydb.commit()


