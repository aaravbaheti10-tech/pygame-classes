class Animal:
    def __init__(self):
        print("animal class object is being created")
    def eat(self):
        print("animal is eating")
class Dog(Animal):
    def __init__(self):
        super().__init__()
        print("dog class object is being created")
    def bark(self):
        print("dog is barking")
class Cat(Animal):
    def __init__(self):
        super().__init__()
        print("cat class object is being created")
    def meow(self):
        print("cat is meowing")

Dog1 = Dog()
Cat1 = Cat()
Dog1.bark()
Cat1.meow()
Dog1.eat()