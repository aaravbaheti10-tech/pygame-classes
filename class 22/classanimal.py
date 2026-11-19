class Animal:
    def __init__(self,animalname,sound):
        self.name = animalname
        self.sound = sound
        print(f"one object for animal is created")
    def speak(self):
        print(f"{self.name} makes {self.sound} sound")
dog = Animal("dog", "bark")
cat = Animal("cat","meow")
dog.speak()
cat.speak()
