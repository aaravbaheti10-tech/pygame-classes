num = int(input("put in your number: "))
i=0
j=0
while i < num:
    i+=1
    while j < i:
        j+=1
        print("*",end=" ")
    print()