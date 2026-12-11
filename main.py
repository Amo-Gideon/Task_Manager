from task_manager.manager import TaskManager
from database import initialize_database

def main():
    initialize_database()
    manager = TaskManager()

    print("Welcome to the Task Manager!")

    running = True

    while running:
        print("\n========== TASK MANAGER ==========")
        print("1. Add task")
        print("2. View tasks")
        print("3. Complete task")
        print("4. Exit")
        print("5. Delete task")

        choice = input("Choose an option ")

        if choice == "1":
            task = input("Add task name ").strip()

            if not task:
                print("Task name cannot be empty.")
            else:
                manager.add_task(task)
                print("Task successfully added.")
        
        elif choice == "2":
            tasks = manager.get_tasks()

            if not tasks:
                print("No tasks available.")

            else:
                for task in tasks:
                    print(
                        f"Task_ID: {task.task_id}, "
                        f"Name: {task.name}, "
                        f"Completion Status: {task.completed}"
                    )

        elif choice == "3":
            try:
                task_id = int(input("Enter a task ID: "))

                result = manager.update_task(task_id, True)

                if result:
                    print("Task successfully completed!")
                else:
                    print("Task not found.")
            
            except ValueError:
                print("Please enter a valid numeric ID.")

        elif choice == "4":
            print("Thank you for using Task Manager. Goodbye!")
            running = False

        elif choice == "5":
            try:
                task_id = int(input("Enter the task id: "))
            except ValueError:
                print("Enter a valid number")
                continue

            check = manager.delete_task(task_id)
            if check:
                print("Task successfully deleted.")
            else:
                print("Task ID not found. ")

        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()