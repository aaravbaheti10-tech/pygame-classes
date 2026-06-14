
def change(Fa):
    cel = (Fa -32)*5/9
    return cel
x = change(32)
print(x)
y = lambda temp: (temp-32)*5/9
print(y(32))