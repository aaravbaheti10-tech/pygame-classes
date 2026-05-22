num = int(input("put in the number you want to reverse: "))
reverse = 0
while num > 0:
    reverse = reverse + num
    print (reverse)
    num = num//10
