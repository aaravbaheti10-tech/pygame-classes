listofitems=[]
for i in range(5):
    item =input("put in the item: ")
    listofitems.append(item)
print(listofitems)
listofitems.pop()
print(listofitems)
index =int( input("remove 1 item with index:"))
listofitems.pop(index)
print(listofitems)
remove = input("remove 1 item")
listofitems.remove(remove)
print(listofitems)