todo = []
def modifytask():
    taskname = input("put in your task: ")
    
    y = todo.index(taskname)
    todo[y] = input("enter new task: ")
    print("task has been updated")
def addtask():
    taskname = input("put in your tasks: ")
    todo.append(taskname)
    print(f"{taskname} has been added")
def remtask():
    print(todo)
    remove = input("write the task to remove: ")
    todo.remove(remove)
def displaytask():
    print(todo)
while True:
    print (f"""

        1. add tasks
        2. remove tasks
        3. display tasks
        4. exit
        5. modify task""")
    choice = int(input("put in your choice: "))
    if choice  == 1:
        addtask()
    elif choice  == 2:
        remtask()
    elif choice == 3:
        displaytask()
    elif choice == 4:
        break
    elif choice == 5:
        modifytask()
    else:
        print("invalid")