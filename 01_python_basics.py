"""
PYTHON BASICS - LESSON 1
========================
Welcome to Python! Let's start with the fundamentals.
"""

# ==========================================
# 1. VARIABLES AND DATA TYPES
# ==========================================

# Variables store data. You don't need to declare types in Python!
name = "Alice"              # String (text)
age = 25                    # Integer (whole number)
height = 5.6                # Float (decimal number)
is_student = True           # Boolean (True or False)

print("=== Variables ===")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Height: {height}")
print(f"Is student: {is_student}")

# ==========================================
# 2. BASIC OPERATORS
# ==========================================

print("\n=== Math Operators ===")
a = 10
b = 3

print(f"Addition: {a} + {b} = {a + b}")
print(f"Subtraction: {a} - {b} = {a - b}")
print(f"Multiplication: {a} * {b} = {a * b}")
print(f"Division: {a} / {b} = {a / b}")
print(f"Integer Division: {a} // {b} = {a // b}")
print(f"Modulus (remainder): {a} % {b} = {a % b}")
print(f"Power: {a} ** {b} = {a ** b}")

# ==========================================
# 3. STRINGS
# ==========================================

print("\n=== Strings ===")
greeting = "Hello, World!"
print(greeting)
print(f"Length: {len(greeting)}")
print(f"Uppercase: {greeting.upper()}")
print(f"Lowercase: {greeting.lower()}")
print(f"Replace: {greeting.replace('World', 'Python')}")

# String concatenation
first_name = "John"
last_name = "Doe"
full_name = first_name + " " + last_name
print(f"Full name: {full_name}")

# ==========================================
# 4. LISTS (Arrays)
# ==========================================

print("\n=== Lists ===")
fruits = ["apple", "banana", "cherry", "orange"]
print(f"Fruits: {fruits}")
print(f"First fruit: {fruits[0]}")
print(f"Last fruit: {fruits[-1]}")

# Adding items
fruits.append("grape")
print(f"After adding grape: {fruits}")

# List length
print(f"Number of fruits: {len(fruits)}")

# ==========================================
# 5. DICTIONARIES (Key-Value Pairs)
# ==========================================

print("\n=== Dictionaries ===")
person = {
    "name": "Alice",
    "age": 25,
    "city": "New York",
    "hobbies": ["reading", "coding", "gaming"]
}

print(f"Person: {person}")
print(f"Name: {person['name']}")
print(f"Age: {person['age']}")
print(f"Hobbies: {person['hobbies']}")

# Adding new key-value pair
person["email"] = "alice@example.com"
print(f"Updated person: {person}")

# ==========================================
# 6. USER INPUT
# ==========================================

print("\n=== User Input ===")
print("Try running this interactively!")
# Uncomment the lines below to try user input:
# user_name = input("What's your name? ")
# print(f"Nice to meet you, {user_name}!")

# ==========================================
# TRY IT YOURSELF!
# ==========================================

print("\n=== Practice Exercises ===")
print("1. Create a variable with your favorite color")
print("2. Create a list of your top 3 favorite foods")
print("3. Create a dictionary about your favorite movie")
print("4. Calculate the area of a rectangle (length=5, width=3)")
print("\nSee the exercises file for more practice!")
