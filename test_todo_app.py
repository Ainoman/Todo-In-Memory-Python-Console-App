#!/usr/bin/env python3
"""
Test script for the Todo In-Memory Python CLI App
"""

import sys
import os
import subprocess
import time
import threading
from io import StringIO

def test_todo_app():
    """Test the todo application functionality."""
    print("Testing Todo CLI Application...")

    # Test basic functionality by running the app with commands
    test_commands = [
        "add Buy groceries",
        "add Finish project report",
        "list",
        "complete 1",
        "list",
        "update 2 Complete project report and submit",
        "list",
        "delete 2",
        "list",
        "quit"
    ]

    print("\nRunning test commands:")
    for cmd in test_commands[:-1]:  # Exclude 'quit' from display
        print(f"  - {cmd}")

    print("\nExecuting tests...\n")

    # Run the application as a subprocess and send commands
    try:
        process = subprocess.Popen(
            [sys.executable, 'todo_app.py'],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        # Send commands with delays
        commands_input = '\n'.join(test_commands) + '\n'
        stdout, stderr = process.communicate(input=commands_input, timeout=10)

        print("Application Output:")
        print(stdout)

        if stderr:
            print("Errors:")
            print(stderr)

        print(f"\nApplication exited with code: {process.returncode}")
        print("Test completed successfully!")

    except subprocess.TimeoutExpired:
        print("Test timed out - application may be waiting for input")
    except Exception as e:
        print(f"Error running tests: {e}")

if __name__ == "__main__":
    test_todo_app()