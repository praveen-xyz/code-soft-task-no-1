todo_list = []

def add_task():
    task = input("Enter your task: ")
    todo_list.append({"task": task, "status": "pending"})
    print(" Your new task is successfully added.\n")

def view_task():
    print("\n Your To-Do List:")
    if len(todo_list) == 0:
        print("No pending tasks.")
    else:
        for index, task in enumerate(todo_list, 1):
            print(f"{index}. {task['task']} - {task['status']}")

def remove_task():
    if len(todo_list) == 0:
        print("List is empty.")
    else:
        try:
            search_index = int(input("Enter the task number to remove: ")) - 1
            if 0 <= search_index < len(todo_list):
                removed_task = todo_list.pop(search_index)
                print(f"Task removed: {removed_task['task']}")
            else:
                print(" Invalid task number.")
        except ValueError:
            print(" Please enter a valid number.")

def mark_done():
    if len(todo_list) == 0:
        print("List is empty.")
    else:
        try:
            search_index = int(input("Enter the task number to mark as complete: ")) - 1
            if 0 <= search_index < len(todo_list):
                todo_list[search_index]['status'] = 'done'
                print(f"Task '{todo_list[search_index]['task']}' has been marked as complete.")
            else:
                print(" Invalid task number.")
        except ValueError:
            print(" Please enter a valid number.")



def menu():
    while True:
        print("\n--- MENU ---")
        print("1. Add task")
        print("2. View tasks")
        print("3. Remove task")
        print("4. Mark task as complete")
        print("5. Exit")

        choice = input("Enter your choice: ")
        if choice == "1":
            add_task()
        elif choice == "2":
            view_task()
        elif choice == "3":
            remove_task()
        elif choice == "4":
            mark_done()
        elif choice == "5":
            print("Exiting the application.")
            break
        else:
            print(" Invalid choice! Please try again.")

menu()
