num = int (input("put in your number: "))               
originnum = num
count = 0
while num > 0:
    count+= 1
    num//=10
num = originnum
sum = 0
while num > 0:
    ld = num%10
    sum = sum + ld**count
    num = num//10
if sum == originnum:
    print(f"{originnum} is a armstrong number")
else:
    print(f"{sum} is not a armstrong number")