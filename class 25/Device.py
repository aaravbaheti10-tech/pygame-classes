class Device:
    def power_on(self):
        print("device is On")
class Laptop(Device):
    def code(self):
        print("coding in python.")
Laptop1=Laptop()
Laptop1.power_on()
Laptop1.code()
