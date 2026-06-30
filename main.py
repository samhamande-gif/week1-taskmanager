tasks = []


def show_menu():
    print("\n====== TASK MANAGER ======")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")


def add_task():
    task = input("Enter task: ").strip()

    if task == "":
        print("Task cannot be empty.")
    else:
        tasks.append(task)
        print("Task added!")


def view_tasks():
    if not tasks:
        print("No tasks to show.")
    else:
        print("Your tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")


def delete_task():
    if not tasks:
        print("No tasks to delete.")
    else:
        view_tasks()
        task_num = int(input("Enter the number of the task to delete: "))

        if task_num < 1 or task_num > len(tasks):
            print("Invalid task number.")
        else:
            tasks.pop(task_num - 1)
            print("Task deleted!")


while True:
    show_menu()
    choice = input("Choose an option: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        delete_task()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid code")
   



      