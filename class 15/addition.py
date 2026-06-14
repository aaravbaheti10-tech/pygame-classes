def add(*args):
    result = 0
    for i in args:
        result += i
    print(f"the addition of {args} is {result}")
add(1,2,3,4)  
def sub(*args):
    result = 0
    for i in args:
        result -= args
    print(f"the subtraction of {args} is {result}")
add(1,2,3,4)  