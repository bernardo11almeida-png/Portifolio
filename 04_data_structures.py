#!/usr/bin/env python3
"""
Python Data Structures - Lesson 4
Lists, Dictionaries, Tuples, and Sets
"""

print("=== Python Data Structures - Lesson 4 ===")
print()

# 1. Lists
print("1. Lists:")
print("-" * 15)

# Creating lists
numbers = [1, 2, 3, 4, 5]
fruits = ["apple", "banana", "orange"]
mixed = [1, "hello", 3.14, True]

print(f"Numbers: {numbers}")
print(f"Fruits: {fruits}")
print(f"Mixed: {mixed}")
print()

# Accessing elements
print("Accessing elements:")
print(f"First fruit: {fruits[0]}")
print(f"Last fruit: {fruits[-1]}")
print(f"Fruits from index 1 to 2: {fruits[1:3]}")
print()

# Modifying lists
print("Modifying lists:")
fruits[0] = "grape"
print(f"After changing first fruit: {fruits}")

fruits.append("kiwi")
print(f"After adding kiwi: {fruits}")

fruits.insert(1, "mango")
print(f"After inserting mango at index 1: {fruits}")

fruits.remove("banana")
print(f"After removing banana: {fruits}")

popped = fruits.pop()
print(f"Popped item: {popped}")
print(f"After popping: {fruits}")
print()

# List methods
print("List methods:")
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"Original numbers: {numbers}")
print(f"Length: {len(numbers)}")
print(f"Count of 1: {numbers.count(1)}")
print(f"Index of 4: {numbers.index(4)}")

numbers.sort()
print(f"Sorted: {numbers}")

numbers.reverse()
print(f"Reversed: {numbers}")
print()

# 2. Dictionaries
print("2. Dictionaries:")
print("-" * 20)

# Creating dictionaries
person = {
    "name": "Alice",
    "age": 25,
    "city": "New York",
    "is_student": True
}

print("Person dictionary:")
for key, value in person.items():
    print(f"  {key}: {value}")
print()

# Accessing values
print("Accessing values:")
print(f"Name: {person['name']}")
print(f"Age: {person.get('age', 'Unknown')}")
print(f"Job: {person.get('job', 'Not specified')}")
print()

# Modifying dictionaries
print("Modifying dictionaries:")
person["age"] = 26
person["job"] = "Developer"
print(f"After updates: {person}")

# Dictionary methods
print(f"Keys: {list(person.keys())}")
print(f"Values: {list(person.values())}")
print(f"Items: {list(person.items())}")
print()

# 3. Tuples
print("3. Tuples:")
print("-" * 15)

# Creating tuples
coordinates = (10, 20)
colors = ("red", "green", "blue")
single_item = (42,)  # Note the comma for single-item tuple

print(f"Coordinates: {coordinates}")
print(f"Colors: {colors}")
print(f"Single item tuple: {single_item}")
print()

# Accessing tuple elements
print("Accessing tuple elements:")
print(f"First coordinate: {coordinates[0]}")
print(f"Last color: {colors[-1]}")
print(f"Colors from index 1 to 2: {colors[1:3]}")
print()

# Tuple unpacking
print("Tuple unpacking:")
x, y = coordinates
print(f"X coordinate: {x}")
print(f"Y coordinate: {y}")

# Multiple assignment
r, g, b = colors
print(f"Red: {r}, Green: {g}, Blue: {b}")
print()

# 4. Sets
print("4. Sets:")
print("-" * 15)

# Creating sets
fruits_set = {"apple", "banana", "orange", "apple"}  # Duplicates removed
numbers_set = set([1, 2, 3, 2, 4, 3, 5])

print(f"Fruits set: {fruits_set}")
print(f"Numbers set: {numbers_set}")
print()

# Set operations
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

print(f"Set 1: {set1}")
print(f"Set 2: {set2}")
print(f"Union: {set1 | set2}")
print(f"Intersection: {set1 & set2}")
print(f"Difference: {set1 - set2}")
print(f"Symmetric difference: {set1 ^ set2}")
print()

# Set methods
fruits_set.add("grape")
print(f"After adding grape: {fruits_set}")

fruits_set.remove("banana")
print(f"After removing banana: {fruits_set}")

fruits_set.discard("kiwi")  # Safe remove (no error if not found)
print(f"After discarding kiwi: {fruits_set}")
print()

# 5. List Comprehensions
print("5. List Comprehensions:")
print("-" * 25)

# Basic list comprehension
squares = [x**2 for x in range(1, 6)]
print(f"Squares of 1-5: {squares}")

# List comprehension with condition
even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
print(f"Even squares from 1-10: {even_squares}")

# List comprehension with string operations
words = ["hello", "world", "python", "programming"]
word_lengths = [len(word) for word in words]
print(f"Word lengths: {word_lengths}")

# Dictionary comprehension
word_length_dict = {word: len(word) for word in words}
print(f"Word length dictionary: {word_length_dict}")
print()

# 6. Practical Example: Student Grade Manager
print("6. Practical Example - Student Grade Manager:")
print("-" * 45)

# Student data
students = [
    {"name": "Alice", "grades": [85, 90, 78, 92]},
    {"name": "Bob", "grades": [76, 88, 95, 81]},
    {"name": "Charlie", "grades": [92, 87, 89, 94]}
]

print("Student grades:")
for student in students:
    name = student["name"]
    grades = student["grades"]
    average = sum(grades) / len(grades)
    print(f"  {name}: {grades} (Average: {average:.1f})")
print()

# Find student with highest average
best_student = max(students, key=lambda s: sum(s["grades"]) / len(s["grades"]))
best_average = sum(best_student["grades"]) / len(best_student["grades"])
print(f"Best student: {best_student['name']} with average {best_average:.1f}")
print()

# Create grade summary
all_grades = [grade for student in students for grade in student["grades"]]
print(f"All grades: {all_grades}")
print(f"Highest grade: {max(all_grades)}")
print(f"Lowest grade: {min(all_grades)}")
print(f"Class average: {sum(all_grades) / len(all_grades):.1f}")
print()

print("=== End of Lesson 4 ===")
print("Try creating your own data structures and experiment with different operations!")