#OOPS 
#class-->collections of properties and methods 
#objects are the real world entities
class FirstClass:
    msg="Hello World"   #property
    def fun(self,name):
        self.name=name
    def show(self):
        print(self.name)
    def message(self):
        print(self.msg)
f=FirstClass()  #object creation
f.fun("Python")
f.show() 
f.message()       

