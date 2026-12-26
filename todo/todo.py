import json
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