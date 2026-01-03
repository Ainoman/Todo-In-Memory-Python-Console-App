# Todo App Usage Example

Here's a complete example of using the Todo In-Memory Python CLI App:

```
$ python3 todo_app.py
Welcome to the Todo CLI App!
Type 'help' for available commands or 'quit' to exit.

> add Buy groceries
Task added with ID: 1

> add Finish project report
Task added with ID: 2

> add Schedule team meeting
Task added with ID: 3

> list
Your tasks:
  [1] Buy groceries - Incomplete
  [2] Finish project report - Incomplete
  [3] Schedule team meeting - Incomplete

> complete 1
Task 1 marked as complete.

> update 2 Complete project report and submit
Task 2 updated successfully.

> list
Your tasks:
  [1] Buy groceries - Complete
  [2] Complete project report and submit - Incomplete
  [3] Schedule team meeting - Incomplete

> delete 3
Task 3 deleted successfully.

> list
Your tasks:
  [1] Buy groceries - Complete
  [2] Complete project report and submit - Incomplete

> help

Available commands:
  add <description>     - Add a new task
  delete <task_id>      - Remove a task
  update <task_id> <new_description> - Modify a task's description
  list                 - Display all tasks
  complete <task_id>   - Mark a task as complete
  help                 - Show this help message
  quit                 - Exit the application

> quit
Goodbye!
```

This example demonstrates all the core functionality of the application:
- Adding tasks with descriptions
- Viewing the list of tasks
- Marking tasks as complete
- Updating task descriptions
- Deleting tasks
- Using the help command
- Exiting the application