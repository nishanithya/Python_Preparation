#seach mail_id of a person, if there are 2 person with name,then find the id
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
# query="select email from people where name=%s"
# val=('wifi',)
# mycursor.execute(query,val)
# mydb.commit()
# mailid=mycursor.fetchall()
# print("mail id is: ",mailid)
# if (len(mailid)>1):
#     query="select id,email from people where name=%s"
#     val=('wifi',)
#     mycursor.execute(query,val)
#     results=mycursor.fetchall()
#     for x in results:
#         print("id: ",x[0],"mail id is: ",x[1])


#to remove one entry if there is same name twice
query="delete from people where name=%s and id=%s returning id"
val=('wifi',4)
mycursor.execute(query,val)
mydb.commit() #if deleting things,only after we commit its going to be removed and refelected in db else it wont show
results=mycursor.fetchone()[0]
print("removed id",results)