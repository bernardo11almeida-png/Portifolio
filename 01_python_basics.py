#!/usr/bin/env python3
"""
Python Basics - Lesson 1
Variables, Data Types, and Basic Operations
"""

print("=== Python Basics Lesson 1 ===")
print()

# 1. Variables and Data Types
print("1. Variables and Data Types:")
print("-" * 30)

# Different data types
name = "Alice"           # String
age = 25                 # Integer
height = 5.6             # Float
is_student = True        # Boolean
favorite_colors = ["blue", "green", "red"]  # List

print(f"Name: {name} (type: {type(name).__name__})")
print(f"Age: {age} (type: {type(age).__name__})")
print(f"Height: {height} (type: {type(height).__name__})")
print(f"Is student: {is_student} (type: {type(is_student).__name__})")
print(f"Favorite colors: {favorite_colors} (type: {type(favorite_colors).__name__})")
print()

# 2. Basic Operations
print("2. Basic Operations:")
print("-" * 30)

a = 10
b = 3

print(f"a = {a}, b = {b}")
print(f"Addition: a + b = {a + b}")
print(f"Subtraction: a - b = {a - b}")
print(f"Multiplication: a * b = {a * b}")
print(f"Division: a / b = {a / b}")
print(f"Floor division: a // b = {a // b}")
print(f"Modulo: a % b = {a % b}")
print(f"Exponentiation: a ** b = {a ** b}")
print()

# 3. String Operations
print("3. String Operations:")
print("-" * 30)

first_name = "John"
last_name = "Doe"
full_name = first_name + " " + last_name

print(f"First name: {first_name}")
print(f"Last name: {last_name}")
print(f"Full name: {full_name}")
print(f"Full name length: {len(full_name)}")
print(f"Uppercase: {full_name.upper()}")
print(f"Lowercase: {full_name.lower()}")
print()

# 4. Input and Output (commented out for now)
print("4. Input and Output:")
print("-" * 30)
print("To get user input, uncomment the lines below:")
print("# name = input('What\\'s your name? ')")
print("# age = int(input('How old are you? '))")
print("# print(f'Hello, {name}! You are {age} years old.')")
print()

# 5. Type Conversion
print("5. Type Conversion:")
print("-" * 30)

number_str = "123"
number_int = int(number_str)
number_float = float(number_str)

print(f"String: '{number_str}' (type: {type(number_str).__name__})")
print(f"Integer: {number_int} (type: {type(number_int).__name__})")
print(f"Float: {number_float} (type: {type(number_float).__name__})")
print()

print("=== End of Lesson 1 ===")
print("Try modifying the variables and see what happens!")