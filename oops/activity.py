class Vehicle:
    sideMirror = True  
    def __init__(self, color, max_speed):
        self.color = color
        self.max_speed = max_speed
    def display_info(self):
        print("Color:", self.color)
        print("Max Speed:", self.max_speed, "km/h")
        print("Side Mirror Available:", Vehicle.sideMirror)
class Car(Vehicle):
    pass
class Bus(Vehicle):
    pass
car1 = Car("Red", 180)
bus1 = Bus("Yellow", 120)
car1.display_info()
bus1.display_info()




















class Shape:
    def area(self):
        raise NotImplementedError("Area method must be overridden in child class!")
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius  
    def area(self):
        return 3.14 * self.radius * self.radius
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width
class Square(Shape):
    def __init__(self, side):
        self.side = side   
    def area(self):
        return self.side * self.side
shapes = [Circle(4), Rectangle(2, 3), Square(3)]
for s in shapes:
    try:
        print(s.area())
    except NotImplementedError as e:
        print("Error:", e)
