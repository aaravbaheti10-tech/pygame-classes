def add():
    n1 = int(input("put in your number: "))
    n2 = int(input("put in your number: "))
    print (f"{n1} + {n2} = {n1+n2}")
add()
addition= lambda n3,n4: n3+n4
def sub():
    n1 = int(input("put in your number: "))
    n2 = int(input("put in your number: "))
    print (f"{n1} - {n2} = {n1-n2}")
sub()
subtract= lambda n3,n4: n3-n4
print (subtract(18,8))
print (addition (5,6))