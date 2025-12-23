name="nithiya"
print("Hello, " + name + "!")

name=input("Enter your name:")
print("Hello,I am ",name,end=" $\n")
print("I am learning Python programming.",end=" $\n")
print("I am using vs!",end=" $\n")

x = 10
print(type(x))

quote1='hi'
quote2="hello"
quote3='''Hi Hello'''

print(quote1)
print(quote2)
print(quote3)
dob=int(input("Enter your dob:"))
age=2025-dob
print("Your age is:",age)

#to convert int to float
#int(),float(),str()
str=input("Enter a statementt: ")
print("You have entered:",str)
print(len(str))
# find how many  i in the str
print(str.count('i'))
print(str.lower())
print(str.upper())
print(str.title())
print(str.capitalize())
print(str.replace('i','e'))
print(str.split())
print(str.find('a'))
print(str.index('a'))
phone=int(input("Enter your phone number:"))

#operator
a=10
b=5
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b)
print(a//b)#floor division which gives integer value
print(a**b)#exponentiation

stat=input("Enter a word");
#walrus operator

if(totali:=stat.count('i'))>0:
    print(f'The word {stat} has {totali} i\'s')
else:
    print(f'The word {stat} has no i\'s')    


age=int(input("Enter Age:"))
print(age>=18 and age<=21)

x="hello"
y="hello"
z=x
print(x is y)
print(z is x)

 
