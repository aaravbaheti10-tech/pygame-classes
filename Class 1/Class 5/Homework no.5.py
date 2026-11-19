numb1 = int(input("put your first number"))
numb2 = int(input("put your next number:"))
for i in range(numb1,numb2+1):
    remainder = i % 2
    if remainder == 0:
        print(f"{i**2}")
    else:
        print(f"{i**3}")