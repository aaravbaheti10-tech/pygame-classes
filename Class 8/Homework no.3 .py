num = int (input("put in your number: "))               
originnum = num
count = 0
while num > 0:
    count+= 1
    num//=10
print (count)