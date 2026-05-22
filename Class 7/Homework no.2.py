number =int(input("put in the number:"))
originNum = number
oddnum = 0
evennum = 0
while number > 0:
    finlnum=number%10
    remainder=finlnum%2
    if remainder == 0:
        evennum += 1
    else:
        oddnum += 1
    number = number//10
print (f"your number: {originNum}, has {oddnum} of odd numbers, also has {evennum} of even numbers")