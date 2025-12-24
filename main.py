from task_manager import TaskManager

def show_menu():
    print("\nTask Manager", flush=True)
    print("1. View Tasks", flush=True)
    print("2. Add Task", flush=True)
    print("3. Complete Task", flush=True)
    print("4. Delete Task", flush=True)
    print("5. Exit", flush=True)
    print("6. Delete All Tasks", flush=True)

def main():
    manager = TaskManager("data/tasks.json")

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            tasks = manager.list_tasks()
            if not tasks:
                print("No tasks found.")
            else:
                for task in tasks:
                    status = "✓" if task.completed else " "
                    print(f"[{status}] {task.task_id}. {task.title}")

        elif choice == "2":
            title = input("Enter task title: ").strip()
            if title:
                manager.add_task(title)
                print("Task added.")
            else:
                print("Task title cannot be empty.")

        elif choice == "3":
            try:
                task_id = int(input("Enter task ID to complete: "))
                if manager.complete_task(task_id):
                    print("Task marked as completed.")
                else:
                    print("Task not found.")
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "4":
            try:
                task_id = int(input("Enter task ID to delete: "))
                if manager.delete_task(task_id):
                    print("Task deleted.")
                else:
                    print("Task not found.")
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "5":
            print("Goodbye!")
            break

        elif choice == "6":
            confirm = input("Are you sure you want to delete ALL tasks? (y/n): ").lower()
            if confirm == "y":
                manager.clear_tasks()
                print("All tasks deleted.")
            else:
                print("Delete all cancelled.")

        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
