num = int (input ("put in your number"))
origin = num
reverse = 0
while num >0:
    lastdigit = num%10
    reverse = reverse*10 + lastdigit
    num //= 10
num = origin
print (f"{num} reversed is {reverse}")