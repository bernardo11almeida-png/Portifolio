#!/usr/bin/env python3
"""
🐍 Python Learning - Getting Started
====================================

Welcome to your Python learning journey! This script will help you
get started and test that everything is working correctly.
"""

import sys
import os
from datetime import datetime

def welcome_message():
    """Display a welcome message"""
    print("🎉 Welcome to Python Learning!")
    print("=" * 40)
    print(f"Today is: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Python version: {sys.version}")
    print(f"Working directory: {os.getcwd()}")
    print()

def check_environment():
    """Check if the learning environment is set up correctly"""
    print("🔍 Checking your learning environment...")
    print("-" * 35)
    
    # Check Python version
    version = sys.version_info
    if version.major >= 3 and version.minor >= 6:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} - Good to go!")
    else:
        print(f"⚠️ Python {version.major}.{version.minor}.{version.micro} - Consider upgrading to Python 3.6+")
    
    # Check for required directories
    required_dirs = ['lessons', 'examples', 'exercises', 'projects', 'resources']
    for directory in required_dirs:
        if os.path.exists(directory):
            print(f"✅ {directory}/ directory found")
        else:
            print(f"❌ {directory}/ directory missing")
    
    print()

def show_learning_path():
    """Display the recommended learning path"""
    print("🗺️ Your Learning Path:")
    print("-" * 25)
    
    path = [
        ("Week 1-2", "Python Basics", "lessons/01_basics.py"),
        ("Week 2-3", "Control Flow", "lessons/02_control_flow.py"),
        ("Week 3-4", "Data Structures", "Coming soon..."),
        ("Week 4-5", "Functions", "Coming soon..."),
        ("Week 5-6", "Object-Oriented Programming", "Coming soon..."),
        ("Week 6-7", "File Handling & Errors", "Coming soon..."),
        ("Week 7-8", "Libraries & Modules", "Coming soon..."),
        ("Week 8+", "Projects", "projects/ directory"),
    ]
    
    for week, topic, file_path in path:
        status = "✅" if os.path.exists(file_path) else "📝"
        print(f"{status} {week}: {topic}")
        if os.path.exists(file_path):
            print(f"    📁 {file_path}")
        print()

def quick_python_test():
    """Run a quick Python test to make sure everything works"""
    print("🧪 Quick Python Test:")
    print("-" * 20)
    
    try:
        # Test basic operations
        result = 2 + 2
        print(f"✅ Basic math: 2 + 2 = {result}")
        
        # Test string operations
        greeting = "Hello, " + "Python!"
        print(f"✅ String operations: {greeting}")
        
        # Test list operations
        numbers = [1, 2, 3, 4, 5]
        print(f"✅ Lists: {numbers} (length: {len(numbers)})")
        
        # Test dictionary operations
        person = {"name": "Python Learner", "age": 25}
        print(f"✅ Dictionaries: {person['name']} is {person['age']} years old")
        
        # Test function definition
        def greet(name):
            return f"Hello, {name}!"
        
        message = greet("Future Python Developer")
        print(f"✅ Functions: {message}")
        
        print("\n🎉 All tests passed! Your Python environment is ready!")
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        print("Please check your Python installation.")

def show_next_steps():
    """Show recommended next steps"""
    print("\n🚀 Next Steps:")
    print("-" * 15)
    print("1. 📖 Start with: python lessons/01_basics.py")
    print("2. 💪 Practice with: python exercises/01_basics_exercises.py")
    print("3. 🎮 Try examples: python examples/simple_calculator.py")
    print("4. 🏗️ Build projects: python projects/01_todo_list.py")
    print("5. 📚 Read resources: Check out resources/ folder")
    
    print("\n💡 Learning Tips:")
    print("- Code along with the examples")
    print("- Modify code to see what happens")
    print("- Practice daily, even if just 15 minutes")
    print("- Don't be afraid to make mistakes!")
    
    print("\n📖 Helpful Resources:")
    print("- resources/python_cheatsheet.md - Quick reference")
    print("- resources/learning_tips.md - Study strategies")
    print("- README.md - Complete learning roadmap")

def interactive_demo():
    """Run a small interactive demo"""
    print("\n🎯 Interactive Demo:")
    print("-" * 20)
    
    # Simulate user interaction (in real use, you'd use input())
    print("Let's create a simple program together!")
    
    # Get user info (simulated)
    name = "Python Learner"  # input("What's your name? ")
    print(f"What's your name? {name}")
    
    favorite_number = 42  # int(input("What's your favorite number? "))
    print(f"What's your favorite number? {favorite_number}")
    
    # Create a personalized message
    print(f"\n🎉 Hello {name}!")
    print(f"Your favorite number {favorite_number} is {'even' if favorite_number % 2 == 0 else 'odd'}.")
    print(f"In binary, {favorite_number} is: {bin(favorite_number)}")
    print(f"Squared, it's: {favorite_number ** 2}")
    
    # Show some Python magic
    print(f"\n✨ Python Magic:")
    print(f"Your name backwards: {name[::-1]}")
    print(f"Your name in uppercase: {name.upper()}")
    print(f"Length of your name: {len(name)} characters")

def main():
    """Main function to run all checks and demos"""
    welcome_message()
    check_environment()
    show_learning_path()
    quick_python_test()
    interactive_demo()
    show_next_steps()
    
    print("\n" + "="*50)
    print("🐍 Happy Python Learning!")
    print("Remember: Every expert was once a beginner.")
    print("You've got this! 💪")
    print("="*50)

if __name__ == "__main__":
    main()