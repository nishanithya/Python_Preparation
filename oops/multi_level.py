class Vehicle:
    def __init__(self):
        print("Vehicle Constructor")    
    def type(self):
        print("This is a vehicle")
class Car(Vehicle):
    def __init__(self):
        super().__init__()
        print("Car Constructor")
    def four_wheels(self):
        print("Car has 4 wheels")
class SportsCar(Car):
    def __init__(self):
        super().__init__()
        print("SportsCar Constructor")
    def turbo(self):
        print("SportsCar has Turbo Engine!")
s = SportsCar()
s.type()
s.four_wheels()
s.turbo()
