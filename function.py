#function
def fun():
    print("Hello world")
    return 10
def fact(n):
    if n==0 or n==1:
        return 1
    else:
        return n*fact(n-1)

print(fact(10))

#sum of fact
def sum(n):
    s = 0
    for i in range(1,n+1):
        s +=fact(i) // i
    return s
def add(a,b=0):#default argument
    return a+b 

def into(name,age):
    print("I am ",name)
    if age>=18:
        print("I am eligible to vote")
    else:
        print("I am not eligible to vote")

# into(age=20,name="nithiya")#keyword argument     
# def intro(gender, /, *, name, age):
#     print("I am", name)
#     if age >= 18:
#         print("I can vote")
#     else:
#         print("I cannot vote..")

def print_list(L):
    for i in L:
        print(i)

col=['Red','green','yellow','white']
print_list(col)


fruits=['apple','bango','grapes']
print_list(fruits)


def fun(*n):#arbitrary arguments:any number of arguments
    sum=0
    for i in n:
        print(i)
   

fun(1,2,3)
fun(4,5,6,7,8)   

def fun_dict(**data):#arbitrary keyword arguments
    for k,v in data.items():
        print(k,v)
fun_dict(name="nithiya",age=20)        


def person_skills(name, *skills):
    print("Name:", name)
    print("Skills:")
    for skill in skills:
        print("-", skill)

person_skills("Nithiya", "Python", "Java", "C++")        



def SIR(**person):
    print(type(person))
    print("Person has filled the list :", person.keys())
    inp = input("Press c to display the values or q to quit")
    if inp == "c":
        for i in person.keys():
            print(i, ":", person[i])
    else:
        return
SIR(name="Nithiya", age=20, course="B.Tech")
#---------------------------------------------------------
def fun_dict(name, sub, batch):
    print("I am", name, ", I am learning", sub, "in", batch, "batch.")

p = {"name": "Nagaraj"}
fun_dict(**p)
#--------------------------------------------------------
def fun_dict(name, subject, batch):
    print("I am", name, ", I am learning", subject, "in", batch, "batch.")

p = {"name": "Nagaraj", "subject": "Python", "batch": "PDA3"}
fun_dict(**p)   # unpacking the dictionary


def fun_list(skill1, skill2, skill3):
    print("I have following skills:")
    print("\t", skill1, "\n\t", skill2, "\n\t", skill3)

skills = ["C", "Java", "Python"]
fun_list(*skills)   # unpacking the list
