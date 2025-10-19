import json
try:
    with open("todolist.json", "r") as file:
        tasks = json.load(file)
except FileNotFoundError:
    tasks = []

#starter tasks
# tasks = [{"description": "Buy groceries", "complete": False},
       #  {"description": "Walk the dog", "complete": True},
       #  {"description": "Read a book", "complete": False}]

#adds task to disctionary
def add_task(description):
    tasks.append({"description": description, "complete": False})
    with open("todolist.json", "w") as file:
        json.dump(tasks, file)
#marks task as complete
def complete_task(index):
    if 0 <= index < len(tasks):
        tasks[index]["complete"] = True
#lists all tasks with their status
def list_tasks():
    for i, task in enumerate(tasks):
        status = "✓" if task["complete"] else "✗"
        print(f"{i}. [{status}] {task['description']}")

#main loop for user interaction
print("\nTo-Do List Menu:")
working = True
while working:
    command = input("A: Add Task, V: View Tasks, C: Complete Task, Q: Quit \nEnter command: ")
    if command.upper() == "A":
        desc = input("Enter task description: ")
        add_task(desc)
    elif command.upper() == "V":
        list_tasks()
    elif command.upper() == "C":
        index = int(input("Enter task number to complete: "))
        complete_task(index)
    elif command.upper() == "Q":
        working = False
    else:
        print("Invalid command. Please try again.")
print("Exiting To-Do List. Goodbye!")
