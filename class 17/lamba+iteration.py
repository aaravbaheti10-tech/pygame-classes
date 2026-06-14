temps = [100,99,97,101,103,98]
def change(fa):
    cel = (fa -32)*5/9
    return cel
fars =[]
for i in temps:
    fars.append(change(i))

print (fars)
print ("----------------------------------")
fars =list(map(change,temps))
print(fars)
print ("----------------------------------")
print(list(map(lambda fa:(fa-32)*5/9,[100,99,97,101,103,98])))