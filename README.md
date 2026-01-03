# Todo In-Memory Python CLI App

A simple command-line interface (CLI) todo application that allows users to manage their tasks efficiently. This application stores all data in memory during runtime and provides basic todo functionality.

## Features

- Add new tasks to your todo list
- View all current tasks with their status
- Update existing task descriptions
- Delete tasks that are no longer needed
- Mark tasks as complete to track progress

## Requirements

- Python 3.13 or higher
- No external dependencies (uses only Python standard library)

## Usage

Run the application with Python:

```bash
python todo_app.py
```

Once the application is running, you can use the following commands:

### Available Commands

- `add <description>` - Add a new task with the given description
- `delete <task_id>` - Remove a task by its ID
- `update <task_id> <new_description>` - Modify a task's description
- `list` - Display all tasks with their status
- `complete <task_id>` - Mark a task as complete
- `help` - Show available commands
- `quit` - Exit the application

### Example Usage

```
> add Buy groceries
Task added with ID: 1

> add Finish project report
Task added with ID: 2

> list
Your tasks:
  [1] Buy groceries - Incomplete
  [2] Finish project report - Incomplete

> complete 1
Task 1 marked as complete.

> list
Your tasks:
  [1] Buy groceries - Complete
  [2] Finish project report - Incomplete

> update 2 Complete project report and submit
Task 2 updated successfully.

> list
Your tasks:
  [1] Buy groceries - Complete
  [2] Complete project report and submit - Incomplete

> quit
Goodbye!
```

## Technical Details

- All data is stored in memory and will be lost when the application exits
- Task IDs are assigned sequentially starting from 1
- Each task has a description and completion status
- The application validates input and provides appropriate error messages