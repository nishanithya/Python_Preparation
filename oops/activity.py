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
