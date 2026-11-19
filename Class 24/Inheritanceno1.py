class Vehicle:
    def move(self):
        print("vehicle is moving")
class Car(Vehicle):
    def honk(self):
        print("car is honking")
class Bike(Vehicle):
    def kick_start(self):
        print("bike is kick-starting")
Car1 = Car()
Bike1 = Bike()
Car1.honk()
Car1.move()
Bike1.kick_start()
Bike1.move()
