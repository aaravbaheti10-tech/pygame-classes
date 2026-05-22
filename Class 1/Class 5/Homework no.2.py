numb1 = int(input("chose your starting number"))
numb2 =   int(input("chose your ending number"))
for i in range (numb1,numb2+1):
    remainder= i % 2
    if remainder == 0:
        print (f"{i} is a even number")