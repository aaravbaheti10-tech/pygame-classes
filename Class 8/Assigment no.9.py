#
num = int(input("put in your numbers:"))
origin=num
evennum = 1
oddnum = 0
# num =  346
while num>0:
    finalnum = num%10
    rem = finalnum%2
    if rem == 0:
        evennum = evennum*finalnum 
    else:
        oddnum= finalnum + oddnum
    num//=10
print(f"your number : {origin}, has an odd sum of {oddnum}, and has a product of {evennum}")