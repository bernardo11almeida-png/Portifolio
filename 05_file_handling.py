#!/usr/bin/env python3
"""
Python File Handling - Lesson 5
Reading from and writing to files
"""

import os
import json
from datetime import datetime

print("=== Python File Handling - Lesson 5 ===")
print()

# 1. Basic File Operations
print("1. Basic File Operations:")
print("-" * 30)

# Create sample data
sample_text = """Hello, World!
This is a sample text file.
It contains multiple lines.
We'll use this for file handling examples.
"""

# Write to a file
print("Writing to file...")
with open("sample.txt", "w") as file:
    file.write(sample_text)
print("File 'sample.txt' created successfully!")
print()

# Read from a file
print("Reading from file...")
with open("sample.txt", "r") as file:
    content = file.read()
    print("File content:")
    print(content)
print()

# 2. Different File Reading Methods
print("2. Different File Reading Methods:")
print("-" * 40)

# Read line by line
print("Reading line by line:")
with open("sample.txt", "r") as file:
    for line_num, line in enumerate(file, 1):
        print(f"  Line {line_num}: {line.strip()}")
print()

# Read all lines into a list
print("Reading all lines into a list:")
with open("sample.txt", "r") as file:
    lines = file.readlines()
    print(f"Number of lines: {len(lines)}")
    for i, line in enumerate(lines):
        print(f"  Line {i+1}: {line.strip()}")
print()

# 3. File Modes
print("3. File Modes:")
print("-" * 15)

# Append mode
print("Appending to file...")
with open("sample.txt", "a") as file:
    file.write("\nThis line was appended!")
print("Line appended successfully!")
print()

# Read the updated file
print("Updated file content:")
with open("sample.txt", "r") as file:
    print(file.read())
print()

# 4. Error Handling
print("4. Error Handling:")
print("-" * 20)

# Try to read a non-existent file
try:
    with open("nonexistent.txt", "r") as file:
        content = file.read()
except FileNotFoundError:
    print("File 'nonexistent.txt' not found!")
    print("This is expected behavior.")
print()

# 5. Working with CSV-like Data
print("5. Working with CSV-like Data:")
print("-" * 35)

# Create CSV data
csv_data = """Name,Age,City
Alice,25,New York
Bob,30,Los Angeles
Charlie,35,Chicago
"""

# Write CSV data
with open("people.csv", "w") as file:
    file.write(csv_data)
print("CSV file 'people.csv' created!")

# Read and parse CSV data
print("Reading CSV data:")
with open("people.csv", "r") as file:
    lines = file.readlines()
    for i, line in enumerate(lines):
        if i == 0:
            print(f"  Header: {line.strip()}")
        else:
            parts = line.strip().split(",")
            print(f"  Person {i}: {parts[0]}, {parts[1]} years old, from {parts[2]}")
print()

# 6. Working with JSON Data
print("6. Working with JSON Data:")
print("-" * 30)

# Create a dictionary to save as JSON
data = {
    "students": [
        {"name": "Alice", "age": 25, "grades": [85, 90, 78]},
        {"name": "Bob", "age": 30, "grades": [76, 88, 95]},
        {"name": "Charlie", "age": 35, "grades": [92, 87, 89]}
    ],
    "class_info": {
        "subject": "Python Programming",
        "instructor": "Dr. Smith",
        "semester": "Fall 2024"
    }
}

# Write JSON data
with open("students.json", "w") as file:
    json.dump(data, file, indent=2)
print("JSON file 'students.json' created!")

# Read JSON data
with open("students.json", "r") as file:
    loaded_data = json.load(file)
    print("Loaded JSON data:")
    print(f"  Class: {loaded_data['class_info']['subject']}")
    print(f"  Instructor: {loaded_data['class_info']['instructor']}")
    print(f"  Number of students: {len(loaded_data['students'])}")
    for student in loaded_data['students']:
        avg_grade = sum(student['grades']) / len(student['grades'])
        print(f"    {student['name']}: {student['age']} years old, avg grade: {avg_grade:.1f}")
print()

# 7. File Information
print("7. File Information:")
print("-" * 20)

files_to_check = ["sample.txt", "people.csv", "students.json"]

for filename in files_to_check:
    if os.path.exists(filename):
        file_size = os.path.getsize(filename)
        print(f"  {filename}: {file_size} bytes")
    else:
        print(f"  {filename}: File not found")
print()

# 8. Practical Example: Log File Creator
print("8. Practical Example - Log File Creator:")
print("-" * 40)

def log_message(message, log_file="app.log"):
    """Log a message with timestamp to a file"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] {message}\n"
    
    with open(log_file, "a") as file:
        file.write(log_entry)

# Create some log entries
log_message("Application started")
log_message("User logged in: alice")
log_message("Data processing completed")
log_message("User logged out: alice")
log_message("Application shutdown")

print("Log entries created in 'app.log'")
print("Log file content:")
with open("app.log", "r") as file:
    print(file.read())
print()

# 9. Cleanup (optional)
print("9. Cleanup:")
print("-" * 10)

# Ask if user wants to clean up files
cleanup_files = ["sample.txt", "people.csv", "students.json", "app.log"]
print("Created files:")
for filename in cleanup_files:
    if os.path.exists(filename):
        print(f"  - {filename}")

print("\nTo clean up these files, you can delete them manually or run:")
print("rm sample.txt people.csv students.json app.log")
print()

print("=== End of Lesson 5 ===")
print("Try creating your own files and experiment with different file operations!")