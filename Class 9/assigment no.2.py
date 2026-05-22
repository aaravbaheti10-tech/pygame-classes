num = int (input ("put in your number: "))
num2 = int (input("put in your ending number"))
for n in range (num,num2+1):
    i = 0
    while i <= 10:
        i+=1
        print(f"{n} x {i} = {n*i}")

    print ("---------------------------------------------------")