class Person:
    def __init__(self,name):
        self.name = name
    def display(self):
        print(f"Name : {self.name}")
class Student(Person):
    def __init__(self,name,grade):
        super().__init__(name)
        self.grade = grade
    def display(self):
        super().display()
        print(f"Grade : {self.grade}")
p1 = Person("xyz")
s1 = Student("aarav",7)
s1.display()
print("-----------")
p1.display()
