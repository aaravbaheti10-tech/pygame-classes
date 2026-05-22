product=1
number=(int(input("pick a number: ")))
number = number+1
i=1
while i<number:
  product=product*i
  print(i,product)
  i=i+1
print (f"the product is {product}")