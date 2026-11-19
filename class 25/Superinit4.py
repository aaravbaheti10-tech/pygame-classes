class Animal:
    def __init__(self,name):
        self.name = name
    def eat(self):
        print(f"{self.name} is eating")
class Cat(Animal):
    def __init__(self, name):
        super().__init__(name)
    def meow(self):
        print(f"cat is meowing")
class Dog(Animal):
    def __init__(self, name):
        super().__init__(name)
    def bark(self):
        print(f"dog is barking")
Dog1 = Dog("dog")
Cat1 = Cat("cat")
Dog1.eat()
Dog1.bark()
Cat1.meow()