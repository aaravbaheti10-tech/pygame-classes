count = 0
num = int(input("put in your number:"))
while num >0:
    remainingnum = num%10
    num = num//10
    count = count + 1
print(f"the amount of numbers in your questions were {count}")