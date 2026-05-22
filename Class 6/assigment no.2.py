numb1=int(input("put your first number"))
numb2 = int(input("put the next number"))
while numb1<=numb2:
    remainder = numb1%2
    if remainder ==0:
        print(f"{numb1**2}")
    else:
        print(f"{numb1**3}")
    numb1 += 1