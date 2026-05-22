num = int(input("put in your numbers"))
power=0
while num > 0:
    power = power + (num%10)
    num = num//5
print(power)