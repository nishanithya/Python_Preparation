class Car:
    def __init__(self,brand):
        self.brand=brand
        self.Engine=self.Engine()
    def display(self):
        self.engine.status="off"
        print(self.brand)    
    class Engine:
        def __init__(self,status):
            self.status=status
        def show(self):
            print(self.status)
c=Car("Range Rover")
e=c.Engine("On")
c.display()
e.show()
