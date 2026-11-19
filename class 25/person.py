class Person:
    def introduce(self):
        print("hello, I am a person")
class Student(Person):
    def study(self):
        print("student is studying.")
Student1 = Student()
Student1.introduce()
Student1.study()