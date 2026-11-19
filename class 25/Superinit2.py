class Employee:
    def __init__(self,name, salary):
        self.name = name
        self.salary = salary
    def showemployee(self):
        print(f"""

            name : {self.name}
            salary : {self.salary}""")
class Manager(Employee):
    def __init__(self, name, salary,department):
        super().__init__(name, salary)
        self.department = department
    def showdepartment(self):
        print(f"            Department : {self.department}")
Employee1 = Manager("Aarav Baheti",21000,"sales")
Employee1.showemployee()
Employee1.showdepartment()