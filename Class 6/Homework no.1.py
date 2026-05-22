number=(int(input("pick a number: ")))
i=2
while i<number:
  remainder = number%i
  print(number,"divided by",i,"is",remainder)
  if remainder==0:
    print("this number is not a prime number.")
    break
  i=i+1
else:
  print("this number is a prime number.")