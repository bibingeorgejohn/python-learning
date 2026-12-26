# To-Do List (`todo/`)

A menu-driven terminal to-do list app for learning Python. Manage tasks with a numbered menu — add, show, mark done, and delete tasks. Tasks are persisted to `todo/todos.json` and survive between runs.

## Usage

- Run from inside the `todo` directory: `python3 todo.py`

## Features

- **Add**: Enter a task name to add it to the list
- **Show**: View all tasks with numbers, `[x]` / `[ ]` marks, and a count
- **Mark done**: Mark a task as complete by its number
- **Delete**: Remove a task by its number (confirms with y/N)
- **Quit**: Exit the app

## Data

Tasks are saved in `todo/todos.json`. The data file is gitignored so personal tasks are never committed.

---