num = int(input("put in your number: "))
originnum = num
reverse = 0
while num >0 :
    lastdigit = num%10
    reverse = reverse* 10 + lastdigit
    num//=10
if reverse == originnum:
    print(f"{originnum} is a palindrome number")
else:
    print(f"{originnum} is not a palindrome number")