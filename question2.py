class Vehicle:
    def move(self):
        print("Vehicle is moving...")

class Car(Vehicle):
    def move(self):
        print("Driving")

class Plane(Vehicle):
    def move(self):
        print("Flying")

class Boat(Vehicle):
    def move(self):
        print("Sailing")

class Bike(Vehicle):
    def move(self):
        print("Riding")

car = Car()
plane = Plane()
boat = Boat()
bike = Bike()

vehicles = [car, plane, boat, bike]

for v in vehicles:
    v.move()
