import json
import sys
from pathlib import Path


class DataError(Exception):
    pass


DATA_FILE = Path(__file__).resolve().parent / "todos.json"


def load_tasks(path: Path) -> list:
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        raise DataError(f"{path}: invalid JSON ({exc})") from exc
    if not isinstance(data, list):
        raise DataError(f"{path}: expected a list of tasks")
    for item in data:
        if not isinstance(item, dict):
            raise DataError(f"{path}: task must be an object")
        if not isinstance(item.get("text"), str):
            raise DataError(f"{path}: task 'text' must be a string")
        if not isinstance(item.get("done"), bool):
            raise DataError(f"{path}: task 'done' must be a boolean")
    return data


def save_tasks(tasks: list, path: Path) -> None:
    path.write_text(json.dumps(tasks, indent=2) + "\n", encoding="utf-8")


def format_tasks(tasks: list) -> str:
    if not tasks:
        return "No tasks yet."
    lines = []
    for i, task in enumerate(tasks, start=1):
        mark = "x" if task["done"] else " "
        lines.append(f"{i}. {task['text']} [{mark}]")
    lines.append("")
    done_count = sum(1 for t in tasks if t["done"])
    lines.append(f"{len(tasks)} tasks, {done_count} done")
    return "\n".join(lines)


def add_task(tasks: list, text: str) -> bool:
    stripped = text.strip()
    if not stripped:
        return False
    tasks.append({"text": stripped, "done": False})
    return True


def find_index(tasks: list, number: int) -> int | None:
    if 1 <= number <= len(tasks):
        return number - 1
    return None


def mark_done(tasks: list, number: int) -> str:
    idx = find_index(tasks, number)
    if idx is None:
        return "missing"
    if tasks[idx]["done"]:
        return "already"
    tasks[idx]["done"] = True
    return "done"


def delete_task(tasks: list, number: int) -> bool:
    idx = find_index(tasks, number)
    if idx is None:
        return False
    del tasks[idx]
    return True


def ask_number(question: str, count: int) -> int | None:
    if count == 0:
        print("No tasks yet.")
        return None
    while True:
        raw = input(question).strip()
        if not raw.isdigit():
            print("Please enter a number.")
            continue
        number = int(raw)
        if number < 1 or number > count:
            print(f"Please enter a number from 1 to {count}.")
            continue
        return number


def main(data_path: Path = DATA_FILE) -> None:
    try:
        tasks = load_tasks(data_path)
    except DataError as exc:
        print(f"Error: {exc}")
        sys.exit(1)

    while True:
        print()
        print("1. Add task")
        print("2. Show tasks")
        print("3. Mark done")
        print("4. Delete task")
        print("5. Quit")
        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            text = input("Task name: ")
            if add_task(tasks, text):
                save_tasks(tasks, data_path)
                print(format_tasks(tasks))
            else:
                print("Task name cannot be empty.")
        elif choice == "2":
            print(format_tasks(tasks))
        elif choice == "3":
            number = ask_number("Task number: ", len(tasks))
            if number is None:
                continue
            result = mark_done(tasks, number)
            if result == "done":
                save_tasks(tasks, data_path)
                print("Marked done.")
                print(format_tasks(tasks))
            elif result == "already":
                print("Already done.")
            else:
                print("No such task.")
        elif choice == "4":
            number = ask_number("Task number: ", len(tasks))
            if number is None:
                continue
            idx = find_index(tasks, number)
            if idx is None:
                print("No such task.")
                continue
            confirm = input(f'Delete "{tasks[idx]["text"]}"? (y/N): ').strip().lower()
            if confirm == "y":
                delete_task(tasks, number)
                save_tasks(tasks, data_path)
                print("Deleted.")
                print(format_tasks(tasks))
            else:
                print("Kept.")
                print(format_tasks(tasks))
        elif choice == "5":
            print("Goodbye!")
            return
        else:
            print("Please choose 1-5.")


if __name__ == "__main__":
    main()