#!/usr/bin/env python3
"""
Todo In-Memory Python CLI App
A simple command-line interface todo application that manages tasks in memory.
"""

import datetime
from typing import Dict, List, Optional


class Task:
    """Represents a single task in the todo list."""

    def __init__(self, task_id: int, description: str):
        self.id = task_id
        self.description = description
        self.completed = False
        self.created_time = datetime.datetime.now()

    def __str__(self):
        status = "Complete" if self.completed else "Incomplete"
        return f"[{self.id}] {self.description} - {status}"


class TodoApp:
    """Main application class for the todo CLI app."""

    def __init__(self):
        self.tasks: Dict[int, Task] = {}
        self.next_id = 1

    def add_task(self, description: str) -> Optional[int]:
        """Add a new task with the given description."""
        if not description or not description.strip():
            return None

        task_id = self.next_id
        self.tasks[task_id] = Task(task_id, description.strip())
        self.next_id += 1
        return task_id

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID."""
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False

    def update_task(self, task_id: int, new_description: str) -> bool:
        """Update a task's description."""
        if task_id in self.tasks and new_description and new_description.strip():
            self.tasks[task_id].description = new_description.strip()
            return True
        return False

    def list_tasks(self) -> List[Task]:
        """Return all tasks sorted by ID."""
        return sorted(self.tasks.values(), key=lambda x: x.id)

    def complete_task(self, task_id: int) -> bool:
        """Mark a task as complete."""
        if task_id in self.tasks:
            self.tasks[task_id].completed = True
            return True
        return False

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a specific task by ID."""
        return self.tasks.get(task_id)

    def is_valid_task_id(self, task_id: int) -> bool:
        """Check if a task ID exists in the collection."""
        return task_id in self.tasks


def print_help():
    """Print help information for available commands."""
    print("\nAvailable commands:")
    print("  add <description>     - Add a new task")
    print("  delete <task_id>      - Remove a task")
    print("  update <task_id> <new_description> - Modify a task's description")
    print("  list                 - Display all tasks")
    print("  complete <task_id>   - Mark a task as complete")
    print("  help                 - Show this help message")
    print("  quit                 - Exit the application")
    print()


def main():
    """Main application loop."""
    app = TodoApp()

    print("Welcome to the Todo CLI App!")
    print("Type 'help' for available commands or 'quit' to exit.")

    while True:
        try:
            user_input = input("\n> ").strip()

            if not user_input:
                continue

            parts = user_input.split(' ', 2)  # Split into at most 3 parts
            command = parts[0].lower()

            if command == 'quit':
                print("Goodbye!")
                break
            elif command == 'help':
                print_help()
            elif command == 'list':
                tasks = app.list_tasks()
                if not tasks:
                    print("No tasks found.")
                else:
                    print("\nYour tasks:")
                    for task in tasks:
                        print(f"  {task}")
            elif command == 'add':
                if len(parts) < 2:
                    print("Error: Please provide a task description. Usage: add <description>")
                else:
                    description = parts[1]
                    task_id = app.add_task(description)
                    if task_id is not None:
                        print(f"Task added with ID: {task_id}")
                    else:
                        print("Error: Task description cannot be empty.")
            elif command == 'delete':
                if len(parts) < 2:
                    print("Error: Please provide a task ID. Usage: delete <task_id>")
                else:
                    try:
                        task_id = int(parts[1])
                        if app.delete_task(task_id):
                            print(f"Task {task_id} deleted successfully.")
                        else:
                            print(f"Error: Task with ID {task_id} not found.")
                    except ValueError:
                        print("Error: Task ID must be a number.")
            elif command == 'update':
                if len(parts) < 3:
                    print("Error: Please provide both task ID and new description. Usage: update <task_id> <new_description>")
                else:
                    try:
                        task_id = int(parts[1])
                        new_description = parts[2]
                        if app.update_task(task_id, new_description):
                            print(f"Task {task_id} updated successfully.")
                        else:
                            print(f"Error: Could not update task {task_id}. Check if ID exists and description is not empty.")
                    except ValueError:
                        print("Error: Task ID must be a number.")
            elif command == 'complete':
                if len(parts) < 2:
                    print("Error: Please provide a task ID. Usage: complete <task_id>")
                else:
                    try:
                        task_id = int(parts[1])
                        if app.complete_task(task_id):
                            print(f"Task {task_id} marked as complete.")
                        else:
                            print(f"Error: Task with ID {task_id} not found.")
                    except ValueError:
                        print("Error: Task ID must be a number.")
            else:
                print(f"Error: Unknown command '{command}'. Type 'help' for available commands.")

        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except EOFError:
            print("\n\nGoodbye!")
            break


if __name__ == "__main__":
    main()