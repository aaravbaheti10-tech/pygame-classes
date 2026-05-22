n = int(input("put in your number: "))
for j in range (n):
    for i in range (n-j):
        print(i+1,end = " ")
    print (end="\n")