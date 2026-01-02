"""
Docstring for dec30.activity
MySQL-Python
create two tables in database :
1. course1 :cid, cname ---- 1. Java, 2. python
2. student1 : sid, name, phone, city,gender,cid,fee

Q1. display name of the students with their course name in which they are enrolled

Q2. display total fee we are getting from "Java" students

Q3. update the fee of python student, increase it by 100Rs.
I
Q4. update the fee of student when he paid

Q5. remove the student record who has paid the complate fee, now its 0

Q6. count the male students only.

Q7. find the name, city and phone number of students learning Python.

Q8. find the students ,who are not living in the Banglore

Q9. remove the record of students living out of Banglore

q10. how may students left in our table

create like menu and match case
"""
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
""" #inserting values into course table
query="insert into course(cid,cname) values(%s,%s)"
val=[(1,"Python"),(2,"Java",)]
mycursor.executemany(query,val)
mydb.commit()
print(mycursor.rowcount,"records inserted")"""
#inserting values into students table
"""
query="insert into student(sid,name,phone,city,gender,cid,feepaid) values(%s,%s,%s,%s,%s,%s,%s)"
val=[(1,"anna",123456871,'chennai',"F",1,5500),
     (2,"poorani",1234987450,"tiruvallur",'F',2,15000),(
         3,"sophie",9551236584,"Bangalore",'F',2,12000),
         (4,"john",9856321475,"Bangalore",'M',2,15600),
     (5,"karuppa",994165826,"Bangalore","M",1,5500),
     (6,"Kingsley",569871236,"Mysuru","M",2,15600)]

mycursor.executemany(query,val)
mydb.commit()
print(mycursor.rowcount,"rows inserted")
"""
while True:
    print("Menu\n" \
    "1. To display student name,course name sorted by student name\n" \
    "2. Total fee from Java students\n" \
    "3. increase fees of python by 100\n" \
    "4. update the fee of student after payment\n" \
    "5. remove student who closed the balance\n" \
    "6. count male students\n" \
    "7. find name,cityand phn of python students\n" \
    "8. students from bangalore\n" \
    "9. remove banglore students\n" \
    "10. Students left in the table\n" \
    "11. exit()")
    choice=int(input("enter your choice: "))
    match(choice):
        case 1:
            #To display student name,course name sorted by student name
            query="select s.name,c.cname from student s left join course c on s.cid=c.cid  order by s.name asc"
            mycursor.execute(query)
            results=mycursor.fetchall()
            for x in results:
                print(x)
        case 2:
            query="select sum(s.feepaid) from student s  left join course c on c.cid=s.cid where s.cid=2 group by s.cid"
            mycursor.execute(query)
            results=mycursor.fetchone()[0]
            print("Total fee from java students: ",results)
        case 3:
            query="select c.cfee from course c where cid=1"
            mycursor.execute(query)
            results=mycursor.fetchall()
            print("before updation of fee")
            for x in results:
                print(x)
            query1="update course c left join  student s on s.cid=c.cid set c.cfee=c.cfee+100 where c.cid=1 and c.cname='Python'"
            mycursor.execute(query1)
            mydb.commit()
            mycursor.execute(query)
            res=mycursor.fetchall()
            print("after updation")
            for x in res:
                print(x)
        case 4:
            studentname=input("enter the student name")
            stu="select s.name,s.feepaid,c.cfee,c.cfee-s.feepaid as balance from student s left join course c on s.cid=c.cid where name=%s"
            mycursor.execute(stu,(studentname,))
            res=mycursor.fetchall()
            for x, _,_,balance in res:
                print(x,", balance amount: ",balance)
            amount=int(input("enter the amount to be paid"))
            amt="update student set feepaid=feepaid+%s where name=%s"
            mycursor.execute(amt,(amount,studentname))
            mydb.commit()
            mycursor.execute(stu,(studentname,))
            res=mycursor.fetchall()
            for x, _,_,balance in res:
                print(x,", balance amount: ",balance)
        case 5:
            select_query = """
                SELECT s.sid, s.name, s.feepaid, c.cfee, (c.cfee - s.feepaid) AS balance
                FROM student s
                JOIN course c ON s.cid = c.cid
                WHERE c.cfee - s.feepaid <= 0
                """
            mycursor.execute(select_query)
            res = mycursor.fetchall()
            for x, _,_,balance in res:
                print(x,", balance amount: ",balance)
            query="delete s from student s left join course c on c.cid=s.cid where c.cfee-s.feepaid <=0"
            mycursor.execute(query)
            mydb.commit()
            
            print("removed ",mycursor.rowcount," students who completd the full payment ")
        
        case 6:
            query="select count(sid) from student s where gender='M'"
            mycursor.execute(query)
            res=mycursor.fetchone()[0]
            print("Count of male students: ",res)
        case 7:
            query="select s.name,s.city,s.phone from student s left join course c on c.cid=s.cid where c.cname='Python'"
            mycursor.execute(query)
            res=mycursor.fetchall()
            for x in res:
                print(x)

        case 8:
            query="select * from student where city='Bangalore'"
            mycursor.execute(query)
            res=mycursor.fetchall()
            for x in res:
                print(x)
        case 9:
            query="select * from student where city='Bangalore'"
            mycursor.execute(query)
            print("\nbefore deletion\n")
            res=mycursor.fetchall()
            for x in res:
                print(x)
            query1="delete s from student s where s.city='Bangalore'"
            mycursor.execute(query1)
            print("after deletion \n")
            mycursor.execute(query)
            res=mycursor.fetchall()
            for x in res:
                print(x)
            
        case 10:
            query="select count(*) from student"
            mycursor.execute(query)
            res=mycursor.fetchone()[0]
            print("\nstudents left in the table: ",res)

        case 11:
            print("\n ---Thank you!!!---")
            exit()