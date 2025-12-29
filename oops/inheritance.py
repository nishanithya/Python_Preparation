class Person:
    def __init__(self,name):
        self.name=name
        print("Parent class")
    def show(self):
        print("My name is ",self.name)
class Student(Person):
    def __init__(self,name):
        super().__init__(name)
        #print("I am a student")
s=Student("Tom")
s.show()        


    