task=[]
def add_task():
    add=input("Enter task:")
    task.append(add)
    print("Task added successfully")
def view_task():
    if len(task)==0:
        print("No task available")
    else:
        print(task)
def complete_task():
    complete=int(input("Enter task number:"))
    task[complete - 1] = task[complete - 1] + " ✓"
    print("Task completed!")
def delete_task():
    delete=int(input("Enter task number:"))
    if len(task)==0:
        print("No task available")
    else:
        task.pop(delete-1)
        print("Task deleted!")
while True:
    print("===TO-DO LIST===");
    print("1.Add Task")
    print("2.View Task")
    print("3.Complete Task")
    print("4.Delete Task")
    print("5.Exit")
    choice=int(input("Enter choice:"))
    if choice==1:
        add_task()
    elif choice==2:
        view_task()
    elif choice==3:
        complete_task()
    elif choice==4:
        delete_task()
    else:
        break
    
