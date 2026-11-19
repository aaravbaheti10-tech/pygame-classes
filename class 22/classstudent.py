class Student:
    def __init__(self,name,grade,subject):
        self.name = name
        self.grade = grade
        self.subject = subject
    def intro(self):
        print(f"hello, my name is {self.name}, my favorite subject is {self.subject}, my grade is {self.grade}. Nice to meet you!")
    def study(self):
        print(f"my favorite subject to study is {self.subject}")
aarav = Student("aarav baheti","95%","math")
abhishek = Student("Abhishek Baheti", "98%","science")
aarav.intro()
aarav.study()