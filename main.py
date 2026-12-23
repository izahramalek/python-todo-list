from storage import load_tasks
from todo import (
    add_task,
    view_tasks,
    complete_task,
    edit_task,
    delete_task,
    show_summary
)


def display_menu():
    print("\n=======Python To-Do List=======\n")
    print("1. Add task")
    print("2. View tasks")
    print("3. Complete task")
    print("4. Edit task")
    print("5. Delete task")
    print("6. Task summary")
    print("0. Exit")


def main():
    tasks = load_tasks()

    while True:
        display_menu()

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            complete_task(tasks)

        elif choice == "4":
            edit_task(tasks)

        elif choice == "5":
            delete_task(tasks)

        elif choice == "6":
            show_summary(tasks)

        elif choice == "0":
            print("\nThank you for using Python To-Do List. Goodbye!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()

# Application entry point for the Python To-Do List CLI