def add():
    n1 = int(input("put in your number: "))
    n2 = int(input("put in your number: "))
    print(f"addition of {n1} and {n2} is {n1+n2}")
def sub():
    n1 = int(input("put in your number: "))
    n2 = int(input("put in your number: "))
    print(f"subtraction of {n1} and {n2} is {n1-n2}")
def mul():
    n1 = int(input("put in your number: "))
    n2 = int(input("put in your number: "))
    print(f"multiplication of {n1} and {n2} is {n1*n2}")
def div():
    n1 = int(input("put in your number: "))
    n2 = int(input("put in your number: "))
    print(f"division of {n1} and {n2} is {n1/n2}")
while True:
        print(f"""
    --------------calculator---------
        
        1. addition
        2. subtraction
        3. multiplication
        4. division
        5. exit""")
        choice= int(input("enter your option: "))
        if choice == 1:
            add()
        if choice == 2:
            sub()
        if choice == 3:
            mul()
        if choice == 4:
            div()
        if choice == 5:
            print("goodbye!")
            break
        else:
            print("please try again")