num = int (input ("put in your number"))
origin = num
palidrome = 0
while num >0:
    lastdigit = num%10
    palidrome = palidrome*10 + lastdigit
    num //= 10
num = origin
if num == palidrome:
    print (f"{num} is a palindrome number")
else:
    print (f"{num} is not a palindrome number")