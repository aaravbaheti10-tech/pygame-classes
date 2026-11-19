class Vehicle:
    def start(self):
        print("Vehicle is starting")
class Bike(Vehicle):
    def ride(self):
        print("bike is moving")
Bike1=Bike()
Bike1.ride()
Bike1.start()