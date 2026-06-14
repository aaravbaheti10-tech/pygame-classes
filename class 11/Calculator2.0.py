def add():
    n1=int(input("put in your number: "))
    n2=int(input("put in your number: "))
    print(f"the addition of {n1} and {n2} is {n1+n2} ")
def sub():
    n1=int(input("put in your number: "))
    n2=int(input("put in your number: "))
    print(f"the subtraction of {n1} and {n2} is {n1-n2} ")
def mul():
    n1=int(input("put in your number: "))
    n2=int(input("put in your number: "))
    print(f"the multiplication of {n1} and {n2} is {n1*n2} ")
def div():
    n1=int(input("put in your number: "))
    n2=int(input("put in your number: "))
    print(f"the division of {n1} and {n2} is {n1/n2} ")
def grounddiv():
    n1=int(input("put in your number: "))
    n2=int(input("put in your number: "))
    print(f"the ground division of {n1} and {n2} is {n1//n2} ")
def rem():
    n1=int(input("put in your number: "))
    n2=int(input("put in your number: "))
    print(f"the remainder of {n1} and {n2} is {n1%n2} ")
while True:
    print (f"""

        1. addition
        2. subtraction
        3. multiplication
        4. division
        5. ground division
        6. remainder
        7. exit""")
    options= int(input("put in your option:"))
    if options== 1:
        add()
    elif options == 2:
        sub()
    elif options == 3:
        mul()
    elif options == 4:
        div()
    elif options == 5:
        grounddiv()
    elif options == 6:
        rem()
    elif options == 7:
        print("goodbye!")
        break
    else:
        print("invalid")