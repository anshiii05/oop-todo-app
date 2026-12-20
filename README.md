# OOP To-Do App

A command-line task manager written in Python using object-oriented programming. Tasks are saved to a JSON file, so they are still there the next time the app is opened.

## Features
- Add tasks with a title, priority (low/medium/high) and due date
- View all tasks, with a ✔️ or ❌ status for each
- Mark tasks as complete
- Edit a task's title
- Delete a single task, or clear all tasks (asks for confirmation first)
- Filter tasks: show only pending tasks, or only high-priority tasks
- Tasks are saved to `tasks.json` after every change and loaded when the app starts

## Concepts Used
- **Object-oriented programming:** a `Task` class for a single task and a `TaskManager` class that manages the list of tasks
- **CRUD operations:** create, read, update and delete tasks
- **File handling:** saving and loading data in JSON format with Python's `json` module
- **Exception handling:** handles invalid task numbers (`IndexError`), non-numeric input (`ValueError`) and a missing data file on first run (`FileNotFoundError`)

## How to Run
1. Install Python 3.
2. Download `todo_app.py` from this repository.
3. In a terminal, go to the folder containing the file and run:
   ```
   python todo_app.py
   ```

No external libraries are needed.

## Menu
```
===== TO-DO APP =====
1. Add Task
2. View All Tasks
3. Complete Task
4. Delete Task
5. Edit Task
6. Show Pending Tasks
7. Show High Priority Tasks
8. Clear All Tasks
9. Exit
```

## Possible Improvements
- Validate priority and due date input
- Add filtering by due date
