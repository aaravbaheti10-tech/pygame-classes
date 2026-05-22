numb1 = int(input("put your first number:"))
numb2 = int(input("put your second number:"))
for i in range(numb1,numb2):
    remainderof3=i% 3
    if remainderof3 == 0:
        print (i)