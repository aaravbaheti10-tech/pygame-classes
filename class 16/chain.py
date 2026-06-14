def F1():
    print ("this is f1")
    return 16
def F2():
    print ("this is f2")
    return 34 + F1()
def F3():
    print ("this is f3")
    return 17 + F2()
totalvalue = F3()
print(totalvalue)