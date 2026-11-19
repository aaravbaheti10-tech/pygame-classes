import random

x= random.randint(0,1000)
class Bank():
    def __init__(self,balance,number,name):
        self.balance = balance
        self.number = number
        self.name = name
    def deposit(self):
        amount =int(input("how much would you like to deposit: "))
        self.balance = self.balance + amount
        print(f"your new bank balance is {self.balance}")
    def withdraw(self):
        remove = int(input("how much would you like to withdraw:"))
        if self.balance >remove:
            self.balance -= remove
            print(f"your new balance is {self.balance}")
        else:
            print("you do not have enough money in your account")
    def send(self):
        person = input("who would you like to send the money to")
        remove = int(input("how much would you like to send:"))
        if self.balance >remove:
            self.balance -= remove
            print(f"{remove}$ has been given to {person} ")
        else:
            print("you do not have enough money in your account")
    def recieve(self):
        print(f"you have gotten {x}$ from someone")
        self.balance += x
        print(f"your new balance is {self.balance}$")
        
    def info(self):
        print(f"""

            ------account info------
            account owners name: {self.name}
            account number: {self.number}
            account balance:{self.balance}""")
aarav=Bank(100,254,"Aarav Baheti")
while True:
    print("""


        ---------bank menu---------
          1. check account info
          2. deposit money
          3. withrdaw money
          4. send money
          5. check if recieved money
          6. exit""")
    option = int(input("enter an option: "))
    if option == 1:
        aarav.info()
    elif option == 2:
        aarav.deposit()
    elif option == 3:
        aarav.withdraw()
    elif option == 4:
        aarav.send()
    elif option == 5:
        aarav.recieve()
    elif option == 6:
        print("goodbye!")
        break