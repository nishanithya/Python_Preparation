class Student:
    def __init__(self, name, age):
        self.name = name        # instance variable
        self.age = age
        print("Student object created")

s1 = Student("Nisha", 20)
print(s1.name, s1.age)


# Instance variable = personal information of each object
# Static/Class variable = common information shared by all objects