"""
BEGINNER PROJECT: TO-DO LIST MANAGER
=====================================
A simple but complete to-do list application that demonstrates
Python fundamentals in a practical way!

Features:
- Add tasks
- View all tasks
- Mark tasks as complete
- Delete tasks
- Filter tasks by status
- Save/load from file
"""

import json
from datetime import datetime

# ==========================================
# TASK MANAGEMENT FUNCTIONS
# ==========================================

# Our main data structure: list of task dictionaries
tasks = []

def add_task(title, priority="Medium"):
    """Add a new task to the list"""
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "priority": priority,
        "completed": False,
        "created": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    tasks.append(task)
    print(f"\n✅ Task added: '{title}'")

def view_tasks(filter_type="all"):
    """Display all tasks or filter by status"""
    if not tasks:
        print("\n📭 No tasks yet! Add some to get started.")
        return
    
    # Filter tasks based on type
    if filter_type == "completed":
        filtered = [t for t in tasks if t["completed"]]
        header = "✅ COMPLETED TASKS"
    elif filter_type == "pending":
        filtered = [t for t in tasks if not t["completed"]]
        header = "⏳ PENDING TASKS"
    else:
        filtered = tasks
        header = "📝 ALL TASKS"
    
    if not filtered:
        print(f"\n📭 No {filter_type} tasks found.")
        return
    
    # Display tasks
    print("\n" + "=" * 70)
    print(header)
    print("=" * 70)
    
    for task in filtered:
        status = "✅" if task["completed"] else "⏳"
        priority_emoji = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}
        emoji = priority_emoji.get(task["priority"], "⚪")
        
        print(f"\nID: {task['id']} {status}")
        print(f"  {emoji} {task['title']}")
        print(f"  Priority: {task['priority']} | Created: {task['created']}")
    
    print("=" * 70)

def mark_complete(task_id):
    """Mark a task as complete"""
    for task in tasks:
        if task["id"] == task_id:
            if task["completed"]:
                print(f"\n⚠️  Task {task_id} is already completed!")
            else:
                task["completed"] = True
                print(f"\n✅ Task {task_id} marked as complete!")
            return
    
    print(f"\n❌ Task {task_id} not found!")

def delete_task(task_id):
    """Delete a task"""
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            deleted_task = tasks.pop(i)
            print(f"\n🗑️  Deleted: '{deleted_task['title']}'")
            # Re-number remaining tasks
            for j, t in enumerate(tasks[i:], start=i):
                t["id"] = j + 1
            return
    
    print(f"\n❌ Task {task_id} not found!")

def get_statistics():
    """Get statistics about tasks"""
    total = len(tasks)
    completed = sum(1 for t in tasks if t["completed"])
    pending = total - completed
    
    if total == 0:
        completion_rate = 0
    else:
        completion_rate = (completed / total) * 100
    
    return {
        "total": total,
        "completed": completed,
        "pending": pending,
        "completion_rate": completion_rate
    }

# ==========================================
# FILE OPERATIONS
# ==========================================

def save_to_file(filename="tasks.json"):
    """Save tasks to a JSON file"""
    try:
        with open(filename, 'w') as f:
            json.dump(tasks, f, indent=2)
        print(f"\n💾 Tasks saved to {filename}")
    except Exception as e:
        print(f"\n❌ Error saving file: {e}")

def load_from_file(filename="tasks.json"):
    """Load tasks from a JSON file"""
    global tasks
    try:
        with open(filename, 'r') as f:
            tasks = json.load(f)
        print(f"\n📂 Loaded {len(tasks)} tasks from {filename}")
    except FileNotFoundError:
        print(f"\n⚠️  No saved file found. Starting fresh!")
    except Exception as e:
        print(f"\n❌ Error loading file: {e}")

# ==========================================
# USER INTERFACE
# ==========================================

def display_menu():
    """Display the main menu"""
    stats = get_statistics()
    
    print("\n" + "=" * 60)
    print("📝 TO-DO LIST MANAGER")
    print("=" * 60)
    print(f"📊 Stats: {stats['total']} total | "
          f"{stats['completed']} done | "
          f"{stats['pending']} pending | "
          f"{stats['completion_rate']:.0f}% complete")
    print("=" * 60)
    print("\n🎯 Actions:")
    print("  1. Add new task")
    print("  2. View all tasks")
    print("  3. View pending tasks")
    print("  4. View completed tasks")
    print("  5. Mark task as complete")
    print("  6. Delete task")
    print("  7. Save tasks to file")
    print("  8. Load tasks from file")
    print("  0. Exit")
    print("=" * 60)

def get_priority():
    """Get priority level from user"""
    print("\nPriority level:")
    print("  1. High 🔴")
    print("  2. Medium 🟡")
    print("  3. Low 🟢")
    
    while True:
        choice = input("Select priority (1-3, default 2): ").strip()
        if choice == "" or choice == "2":
            return "Medium"
        elif choice == "1":
            return "High"
        elif choice == "3":
            return "Low"
        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")

# ==========================================
# MAIN APPLICATION
# ==========================================

def main():
    """Main application loop"""
    print("\n🎉 Welcome to your To-Do List Manager!")
    print("Stay organized and productive!")
    
    # Try to load existing tasks
    load_from_file()
    
    while True:
        display_menu()
        
        choice = input("\n👉 Enter your choice (0-8): ").strip()
        
        if choice == '0':
            # Exit
            print("\n💾 Don't forget to save your tasks!")
            save_choice = input("Save before exit? (y/n): ").strip().lower()
            if save_choice == 'y':
                save_to_file()
            print("\n👋 Goodbye! Stay productive!")
            break
        
        elif choice == '1':
            # Add task
            title = input("\n📝 Enter task title: ").strip()
            if title:
                priority = get_priority()
                add_task(title, priority)
            else:
                print("\n❌ Task title cannot be empty!")
        
        elif choice == '2':
            # View all tasks
            view_tasks("all")
        
        elif choice == '3':
            # View pending tasks
            view_tasks("pending")
        
        elif choice == '4':
            # View completed tasks
            view_tasks("completed")
        
        elif choice == '5':
            # Mark complete
            try:
                task_id = int(input("\n📝 Enter task ID to mark complete: "))
                mark_complete(task_id)
            except ValueError:
                print("\n❌ Invalid ID! Please enter a number.")
        
        elif choice == '6':
            # Delete task
            try:
                task_id = int(input("\n📝 Enter task ID to delete: "))
                confirm = input(f"⚠️  Are you sure? (y/n): ").strip().lower()
                if confirm == 'y':
                    delete_task(task_id)
                else:
                    print("\n❌ Deletion cancelled.")
            except ValueError:
                print("\n❌ Invalid ID! Please enter a number.")
        
        elif choice == '7':
            # Save to file
            save_to_file()
        
        elif choice == '8':
            # Load from file
            load_from_file()
        
        else:
            print("\n❌ Invalid choice! Please select 0-8.")
        
        input("\nPress Enter to continue...")

# ==========================================
# RUN THE APPLICATION
# ==========================================

if __name__ == "__main__":
    main()

# ==========================================
# LEARNING NOTES
# ==========================================

"""
What you've learned from this project:

1. DATA STRUCTURES:
   - Lists to store multiple tasks
   - Dictionaries to represent each task
   - Working with nested data structures

2. FUNCTIONS:
   - Created modular functions for each feature
   - Used parameters and return values
   - Organized code logically

3. CONTROL FLOW:
   - Main program loop with while
   - Multiple if-elif-else branches
   - Break statements to exit loops

4. FILE I/O:
   - Saving data to JSON files
   - Loading data from files
   - Error handling for file operations

5. STRING FORMATTING:
   - f-strings for dynamic text
   - Emojis for better UI
   - Formatted output

6. LIST COMPREHENSIONS:
   - Filtering tasks by status
   - Counting completed tasks

7. DATETIME:
   - Working with dates and times
   - Formatting timestamps

8. ERROR HANDLING:
   - Try-except blocks
   - Input validation
   - Graceful error messages

ENHANCEMENT IDEAS:
- Add due dates for tasks
- Create categories/tags
- Sort tasks by different criteria
- Add search functionality
- Create a web interface
- Add reminders/notifications
"""
