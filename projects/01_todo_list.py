"""
Project 1: Simple To-Do List
============================

A command-line to-do list application that demonstrates:
- Lists and dictionaries
- File operations
- User input handling
- Basic CRUD operations (Create, Read, Update, Delete)
"""

import json
import os
from datetime import datetime

class TodoList:
    def __init__(self, filename="todos.json"):
        self.filename = filename
        self.todos = self.load_todos()
    
    def load_todos(self):
        """Load todos from file, create empty list if file doesn't exist"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as file:
                    return json.load(file)
            except (json.JSONDecodeError, FileNotFoundError):
                return []
        return []
    
    def save_todos(self):
        """Save todos to file"""
        with open(self.filename, 'w') as file:
            json.dump(self.todos, file, indent=2)
    
    def add_todo(self, task, priority="medium"):
        """Add a new todo item"""
        todo = {
            "id": len(self.todos) + 1,
            "task": task,
            "priority": priority,
            "completed": False,
            "created": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.todos.append(todo)
        self.save_todos()
        print(f"✅ Added: '{task}' (Priority: {priority})")
    
    def list_todos(self, show_completed=True):
        """Display all todos"""
        if not self.todos:
            print("📝 No todos yet! Add some tasks to get started.")
            return
        
        print("\n📋 YOUR TO-DO LIST")
        print("=" * 50)
        
        for todo in self.todos:
            if not show_completed and todo["completed"]:
                continue
            
            status = "✅" if todo["completed"] else "⏳"
            priority_emoji = {"high": "🔴", "medium": "🟡", "low": "🟢"}
            priority_icon = priority_emoji.get(todo["priority"], "⚪")
            
            print(f"{status} [{todo['id']}] {priority_icon} {todo['task']}")
            print(f"    Created: {todo['created']}")
            if todo["completed"]:
                print(f"    Completed: {todo.get('completed_date', 'Unknown')}")
            print()
    
    def complete_todo(self, todo_id):
        """Mark a todo as completed"""
        for todo in self.todos:
            if todo["id"] == todo_id:
                if todo["completed"]:
                    print(f"⚠️ Task '{todo['task']}' is already completed!")
                else:
                    todo["completed"] = True
                    todo["completed_date"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    self.save_todos()
                    print(f"🎉 Completed: '{todo['task']}'")
                return
        print(f"❌ Todo with ID {todo_id} not found!")
    
    def delete_todo(self, todo_id):
        """Delete a todo item"""
        for i, todo in enumerate(self.todos):
            if todo["id"] == todo_id:
                task_name = todo["task"]
                del self.todos[i]
                self.save_todos()
                print(f"🗑️ Deleted: '{task_name}'")
                return
        print(f"❌ Todo with ID {todo_id} not found!")
    
    def get_stats(self):
        """Show statistics about todos"""
        total = len(self.todos)
        completed = sum(1 for todo in self.todos if todo["completed"])
        pending = total - completed
        
        if total == 0:
            print("📊 No todos to show stats for!")
            return
        
        completion_rate = (completed / total) * 100
        
        print("\n📊 TODO STATISTICS")
        print("=" * 30)
        print(f"Total tasks: {total}")
        print(f"Completed: {completed}")
        print(f"Pending: {pending}")
        print(f"Completion rate: {completion_rate:.1f}%")
        
        # Priority breakdown
        priorities = {"high": 0, "medium": 0, "low": 0}
        for todo in self.todos:
            if not todo["completed"]:
                priorities[todo["priority"]] += 1
        
        print(f"\nPending by priority:")
        print(f"🔴 High: {priorities['high']}")
        print(f"🟡 Medium: {priorities['medium']}")
        print(f"🟢 Low: {priorities['low']}")

def demo_todo_list():
    """Demonstrate the todo list functionality"""
    print("🎯 TO-DO LIST APPLICATION DEMO")
    print("=" * 40)
    
    # Create todo list instance
    todo_list = TodoList("demo_todos.json")
    
    # Add some sample todos
    print("\n1. Adding some tasks...")
    todo_list.add_todo("Learn Python basics", "high")
    todo_list.add_todo("Build a calculator", "medium")
    todo_list.add_todo("Read Python documentation", "low")
    todo_list.add_todo("Practice coding daily", "high")
    
    # Show all todos
    print("\n2. Listing all tasks...")
    todo_list.list_todos()
    
    # Complete some tasks
    print("\n3. Completing some tasks...")
    todo_list.complete_todo(1)  # Complete "Learn Python basics"
    todo_list.complete_todo(3)  # Complete "Read Python documentation"
    
    # Show updated list
    print("\n4. Updated task list...")
    todo_list.list_todos()
    
    # Show only pending tasks
    print("\n5. Showing only pending tasks...")
    todo_list.list_todos(show_completed=False)
    
    # Show statistics
    print("\n6. Task statistics...")
    todo_list.get_stats()
    
    # Delete a task
    print("\n7. Deleting a task...")
    todo_list.delete_todo(2)  # Delete "Build a calculator"
    
    # Final list
    print("\n8. Final task list...")
    todo_list.list_todos()
    
    # Clean up demo file
    if os.path.exists("demo_todos.json"):
        os.remove("demo_todos.json")
        print("\n🧹 Cleaned up demo file.")

def interactive_todo_list():
    """Interactive version (for real use)"""
    print("🎯 INTERACTIVE TO-DO LIST")
    print("=" * 30)
    
    todo_list = TodoList()
    
    while True:
        print("\n📋 MENU:")
        print("1. Add task")
        print("2. List tasks")
        print("3. Complete task")
        print("4. Delete task")
        print("5. Show statistics")
        print("6. Quit")
        
        # In a real app, you'd use input() here
        # For demo, let's simulate some choices
        choices = ["2", "1", "2", "3", "2", "5", "6"]
        
        for choice in choices:
            print(f"\nChoice: {choice}")
            
            if choice == "1":
                # In real app: task = input("Enter task: ")
                # In real app: priority = input("Priority (high/medium/low): ") or "medium"
                task = "Sample task"
                priority = "medium"
                print(f"Task: {task}")
                print(f"Priority: {priority}")
                todo_list.add_todo(task, priority)
            
            elif choice == "2":
                todo_list.list_todos()
            
            elif choice == "3":
                todo_list.list_todos(show_completed=False)
                # In real app: todo_id = int(input("Enter task ID to complete: "))
                todo_id = 1
                print(f"Completing task ID: {todo_id}")
                todo_list.complete_todo(todo_id)
            
            elif choice == "4":
                todo_list.list_todos()
                # In real app: todo_id = int(input("Enter task ID to delete: "))
                todo_id = 1
                print(f"Deleting task ID: {todo_id}")
                todo_list.delete_todo(todo_id)
            
            elif choice == "5":
                todo_list.get_stats()
            
            elif choice == "6":
                print("👋 Thanks for using the To-Do List!")
                return
            
            else:
                print("❌ Invalid choice! Please try again.")

if __name__ == "__main__":
    # Run the demo
    demo_todo_list()
    
    print("\n" + "="*60)
    print("💡 This demonstrates file I/O, JSON handling, and OOP!")
    print("Try modifying the code to add new features like:")
    print("- Due dates")
    print("- Categories/tags")
    print("- Search functionality")
    print("- Export to different formats")