import random

x= random.randint(1,100)
def gameplay():
    i=0
    while True:
            n=int(input("put in your guess: "))
            i+=1
            print("number of guesses taken:",i)
            if n<x:
                print("too low")
            elif n>x:
                print("too high")
            elif n == x:
                print("you have guessed correctly!")
                break
def instruction():
    print("you must guess the number which is between 1 and 100, try to guess in the least amount of tries possible!")
while True:
    print(f"""
    --------number guesser game----------
      1. play game
      2. instructions
      3. exit
    """)
    choice=int(input("enter your choice: "))
    if choice == 1:
        gameplay()
    elif choice == 2:
        instruction()
    elif choice == 3:
        print("goodbye!")
        break
    else:
        print("invalid")