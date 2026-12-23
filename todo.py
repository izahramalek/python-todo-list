from storage import save_tasks


def add_task(tasks):
    title = input("Enter task title: ").strip()

    if not title:
        print("Task title cannot be empty.")
        return

    for task in tasks:
        if task["title"].casefold() == title.casefold():
            print("This task already exists.")
            return

    new_task = {
        "title": title,
        "completed": False
    }

    tasks.append(new_task)

    if save_tasks(tasks):
        print("Task added successfully!")
    else:
        tasks.pop()


def view_tasks(tasks):
    if not tasks:
        print("\nYour to-do list is empty.")
        return

    print("\nYour tasks:\n")

    for number, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(f'{number}. {task["title"]} [{status}]')

    print(f"\nCompleted: {sum(task['completed'] for task in tasks)}")
    print(f"Pending: {sum(not task['completed'] for task in tasks)}")


def get_task_index(tasks, action):
    if not tasks:
        print("\nYour to-do list is empty.")
        return None

    view_tasks(tasks)

    number = input(f"\nEnter task number to {action}: ").strip()

    if not number.isdigit():
        print("Please enter a valid number.")
        return None

    index = int(number) - 1

    if index < 0 or index >= len(tasks):
        print("Task number does not exist.")
        return None

    return index


def complete_task(tasks):
    index = get_task_index(tasks, "change status")

    if index is None:
        return

    tasks[index]["completed"] = not tasks[index]["completed"]

    if save_tasks(tasks):
        if tasks[index]["completed"]:
            print("Task marked as completed!")
        else:
            print("Task marked as pending!")
    else:
        tasks[index]["completed"] = not tasks[index]["completed"]


def edit_task(tasks):
    index = get_task_index(tasks, "edit")

    if index is None:
        return

    new_title = input("Enter the new task title: ").strip()

    if not new_title:
        print("Task title cannot be empty.")
        return

    for i, task in enumerate(tasks):
        if i != index and task["title"].casefold() == new_title.casefold():
            print("This task already exists.")
            return

    old_title = tasks[index]["title"]
    tasks[index]["title"] = new_title

    if save_tasks(tasks):
        print("Task updated successfully!")
    else:
        tasks[index]["title"] = old_title


def delete_task(tasks):
    index = get_task_index(tasks, "delete")

    if index is None:
        return

    removed_task = tasks.pop(index)

    if save_tasks(tasks):
        print(f'Task "{removed_task["title"]}" deleted successfully!')
    else:
        tasks.insert(index, removed_task)


def show_summary(tasks):
    total = len(tasks)
    completed = sum(task["completed"] for task in tasks)
    pending = total - completed

    print("\nTask Summary")
    print(f"Total tasks: {total}")
    print(f"Completed: {completed}")
    print(f"Pending: {pending}")