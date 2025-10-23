#!/usr/bin/env python3
"""
Project 2: To-Do List Manager
A simple to-do list application
"""

import json
import os
from datetime import datetime

class TodoList:
    def __init__(self, filename="todos.json"):
        self.filename = filename
        self.todos = self.load_todos()
    
    def load_todos(self):
        """Load todos from file"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as file:
                    return json.load(file)
            except:
                return []
        return []
    
    def save_todos(self):
        """Save todos to file"""
        with open(self.filename, 'w') as file:
            json.dump(self.todos, file, indent=2)
    
    def add_todo(self, task):
        """Add a new todo"""
        todo = {
            "id": len(self.todos) + 1,
            "task": task,
            "completed": False,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.todos.append(todo)
        self.save_todos()
        print(f"Added: {task}")
    
    def list_todos(self):
        """List all todos"""
        if not self.todos:
            print("No todos found!")
            return
        
        print("\n=== Your To-Do List ===")
        for todo in self.todos:
            status = "✓" if todo["completed"] else "○"
            print(f"{todo['id']}. [{status}] {todo['task']} (Created: {todo['created_at']})")
    
    def complete_todo(self, todo_id):
        """Mark a todo as completed"""
        for todo in self.todos:
            if todo["id"] == todo_id:
                todo["completed"] = True
                self.save_todos()
                print(f"Completed: {todo['task']}")
                return
        print(f"Todo with ID {todo_id} not found!")
    
    def delete_todo(self, todo_id):
        """Delete a todo"""
        for i, todo in enumerate(self.todos):
            if todo["id"] == todo_id:
                deleted_task = todo["task"]
                del self.todos[i]
                self.save_todos()
                print(f"Deleted: {deleted_task}")
                return
        print(f"Todo with ID {todo_id} not found!")
    
    def clear_completed(self):
        """Remove all completed todos"""
        initial_count = len(self.todos)
        self.todos = [todo for todo in self.todos if not todo["completed"]]
        removed_count = initial_count - len(self.todos)
        self.save_todos()
        print(f"Removed {removed_count} completed todos")

def main():
    """Main application function"""
    todo_list = TodoList()
    
    print("=== To-Do List Manager ===")
    print("Commands:")
    print("1. Add todo")
    print("2. List todos")
    print("3. Complete todo")
    print("4. Delete todo")
    print("5. Clear completed")
    print("6. Exit")
    
    while True:
        try:
            choice = input("\nEnter your choice (1-6): ")
            
            if choice == "1":
                task = input("Enter task: ").strip()
                if task:
                    todo_list.add_todo(task)
                else:
                    print("Task cannot be empty!")
            
            elif choice == "2":
                todo_list.list_todos()
            
            elif choice == "3":
                todo_list.list_todos()
                try:
                    todo_id = int(input("Enter todo ID to complete: "))
                    todo_list.complete_todo(todo_id)
                except ValueError:
                    print("Please enter a valid ID!")
            
            elif choice == "4":
                todo_list.list_todos()
                try:
                    todo_id = int(input("Enter todo ID to delete: "))
                    todo_list.delete_todo(todo_id)
                except ValueError:
                    print("Please enter a valid ID!")
            
            elif choice == "5":
                confirm = input("Are you sure you want to clear all completed todos? (y/n): ")
                if confirm.lower() == 'y':
                    todo_list.clear_completed()
            
            elif choice == "6":
                print("Goodbye!")
                break
            
            else:
                print("Invalid choice! Please enter 1-6.")
                
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()