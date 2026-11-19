class Employee():
    def __init__(self,name,id,salary,hra,da,tax):
        self.name = name
        self.id = id
        self.salary = salary
        self.hra =hra
        self.da =da
        self.tax =tax
    def calculatetotal(self):
        hraamount = self.salary + (self.hra/100)
        daamount = self.salary+(self.da/100)
        total = self.salary+ hraamount + daamount
        return total
    def calculatenet(self):
        gross = self.calculatetotal()
        tax = gross * (self.tax/100)
        nettotal = gross - tax
        return nettotal
aarav=Employee("aarav baheti","12345",5000,20,40,8)
print (f"your gross salary is {aarav.calculatetotal()}")   
print (f"your net salary is {aarav.calculatenet()}")