import json
import os

DATA_FILE = "tasks.json"


def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            tasks = json.load(file)

        if not isinstance(tasks, list):
            raise ValueError("Invalid data format.")

        for task in tasks:
            if (
                not isinstance(task, dict)
                or not isinstance(task.get("title"), str)
                or not isinstance(task.get("completed"), bool)
            ):
                raise ValueError("Invalid task structure.")

        return tasks

    except (json.JSONDecodeError, ValueError):
        print("Warning: The tasks file is invalid. Starting with an empty list.")
        return []

    except OSError:
        print("Error: Could not read the tasks file.")
        return []


def save_tasks(tasks):
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(tasks, file, ensure_ascii=False, indent=4)

        return True

    except OSError:
        print("Error: Could not save tasks.")
        return False