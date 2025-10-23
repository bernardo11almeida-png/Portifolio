#!/usr/bin/env python3
"""
Python Learning Runner
Execute all lessons and projects in sequence
"""

import os
import sys

def run_lesson(lesson_file, title):
    """Run a lesson file and display its output"""
    print(f"\n{'='*60}")
    print(f"RUNNING: {title}")
    print(f"{'='*60}")
    
    try:
        # Execute the lesson file
        exec(open(lesson_file).read())
    except FileNotFoundError:
        print(f"Error: {lesson_file} not found!")
    except Exception as e:
        print(f"Error running {lesson_file}: {e}")
    
    input("\nPress Enter to continue to the next lesson...")

def main():
    """Main function to run all lessons"""
    print("🐍 Welcome to Python Learning Program! 🐍")
    print("This program will run through all the Python lessons and projects.")
    print("Each lesson will demonstrate different Python concepts.")
    
    # List of lessons and projects
    lessons = [
        ("01_python_basics.py", "Python Basics - Variables, Data Types, and Operations"),
        ("02_control_structures.py", "Control Structures - if/else and Loops"),
        ("03_functions.py", "Functions - Creating and Using Functions"),
        ("04_data_structures.py", "Data Structures - Lists, Dictionaries, Tuples, Sets"),
        ("05_file_handling.py", "File Handling - Reading and Writing Files"),
    ]
    
    projects = [
        ("project_1_calculator.py", "Project 1: Simple Calculator"),
        ("project_2_todo_list.py", "Project 2: To-Do List Manager"),
        ("project_3_guessing_game.py", "Project 3: Number Guessing Game"),
        ("project_4_text_analyzer.py", "Project 4: Text File Analyzer"),
    ]
    
    print(f"\nFound {len(lessons)} lessons and {len(projects)} projects to run.")
    
    # Ask user what they want to run
    print("\nWhat would you like to do?")
    print("1. Run all lessons")
    print("2. Run all projects")
    print("3. Run everything (lessons + projects)")
    print("4. Run specific lesson/project")
    print("5. Exit")
    
    while True:
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == "1":
            print("\n🚀 Starting Python Lessons...")
            for lesson_file, title in lessons:
                run_lesson(lesson_file, title)
            print("\n✅ All lessons completed!")
            break
            
        elif choice == "2":
            print("\n🚀 Starting Python Projects...")
            for project_file, title in projects:
                run_lesson(project_file, title)
            print("\n✅ All projects completed!")
            break
            
        elif choice == "3":
            print("\n🚀 Starting Complete Python Learning Program...")
            
            # Run lessons
            print("\n📚 LESSONS SECTION")
            for lesson_file, title in lessons:
                run_lesson(lesson_file, title)
            
            # Run projects
            print("\n🛠️  PROJECTS SECTION")
            for project_file, title in projects:
                run_lesson(project_file, title)
            
            print("\n🎉 Complete Python Learning Program finished!")
            break
            
        elif choice == "4":
            print("\nAvailable lessons and projects:")
            print("\nLessons:")
            for i, (_, title) in enumerate(lessons, 1):
                print(f"  {i}. {title}")
            
            print("\nProjects:")
            for i, (_, title) in enumerate(projects, len(lessons) + 1):
                print(f"  {i}. {title}")
            
            try:
                selection = int(input(f"\nEnter number (1-{len(lessons) + len(projects)}): "))
                if 1 <= selection <= len(lessons):
                    lesson_file, title = lessons[selection - 1]
                    run_lesson(lesson_file, title)
                elif len(lessons) < selection <= len(lessons) + len(projects):
                    project_file, title = projects[selection - len(lessons) - 1]
                    run_lesson(project_file, title)
                else:
                    print("Invalid selection!")
            except ValueError:
                print("Please enter a valid number!")
            break
            
        elif choice == "5":
            print("Goodbye! Happy learning! 🐍")
            break
            
        else:
            print("Invalid choice! Please enter 1-5.")

if __name__ == "__main__":
    main()