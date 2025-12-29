class Person:
    def __init__(self, name, age,city):
        self.name = name
        self.age = age
        self.city = city
    def show(self):
        return (f"Name: {self.name}, Age: {self.age}, City: {self.city}")    

    def __str__(self):
        return f"Person(Name: {self.name}, Age: {self.age}, City: {self.city})"
    
n=input("Enter name")
age=int(input("Enter age"))
city=input("Enter city")
p1=Person(n,age,city)   
p1.show()
print(p1)