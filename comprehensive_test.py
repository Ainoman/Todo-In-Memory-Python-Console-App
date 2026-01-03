#!/usr/bin/env python3
"""
Comprehensive test script for the Todo In-Memory Python CLI App
"""

import sys
import subprocess

def test_comprehensive():
    """Run comprehensive tests on the todo application."""
    print("Running Comprehensive Tests for Todo CLI Application...")

    # Test 1: Add tasks
    print("\n1. Testing ADD functionality:")
    commands_1 = ["add Buy groceries", "add Finish project report", "list", "quit"]
    run_test_session(commands_1, "Add and List Test")

    # Test 2: Complete tasks
    print("\n2. Testing COMPLETE functionality:")
    commands_2 = ["add Task to complete", "list", "complete 1", "list", "quit"]
    run_test_session(commands_2, "Complete Task Test")

    # Test 3: Update tasks
    print("\n3. Testing UPDATE functionality:")
    commands_3 = ["add Original task description", "list", "update 1 Updated task description", "list", "quit"]
    run_test_session(commands_3, "Update Task Test")

    # Test 4: Delete tasks
    print("\n4. Testing DELETE functionality:")
    commands_4 = ["add Task to delete", "add Another task", "list", "delete 1", "list", "quit"]
    run_test_session(commands_4, "Delete Task Test")

    # Test 5: Error handling
    print("\n5. Testing ERROR HANDLING:")
    commands_5 = ["add Valid task", "complete 999", "update 999 New description", "delete 999", "list", "quit"]
    run_test_session(commands_5, "Error Handling Test")

    # Test 6: Help command
    print("\n6. Testing HELP functionality:")
    commands_6 = ["help", "quit"]
    run_test_session(commands_6, "Help Command Test")

    print("\nAll comprehensive tests completed!")


def run_test_session(commands, test_name):
    """Run a test session with given commands."""
    print(f"   Running: {test_name}")

    try:
        process = subprocess.Popen(
            [sys.executable, 'todo_app.py'],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        commands_input = '\n'.join(commands) + '\n'
        stdout, stderr = process.communicate(input=commands_input, timeout=10)

        # Print a brief summary of the output
        lines = stdout.split('\n')
        task_lines = [line for line in lines if line.strip().startswith('  [') or 'Task' in line or 'No tasks' in line]

        if task_lines:
            print(f"     Output: {task_lines[:5]}")  # Show first 5 task-related lines
        else:
            print("     Output: (no task lines found)")

        if stderr:
            print(f"     Errors: {stderr[:100]}...")  # Truncate long errors

    except subprocess.TimeoutExpired:
        print("     Test timed out")
    except Exception as e:
        print(f"     Error: {e}")


if __name__ == "__main__":
    test_comprehensive()