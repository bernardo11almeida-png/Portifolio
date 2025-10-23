# Python Learning Guide 🐍

Welcome to your Python learning journey! This guide will take you from absolute beginner to confident Python programmer.

## Table of Contents
1. [Getting Started](#getting-started)
2. [Python Basics](#python-basics)
3. [Control Structures](#control-structures)
4. [Functions](#functions)
5. [Data Structures](#data-structures)
6. [File Handling](#file-handling)
7. [Practice Projects](#practice-projects)
8. [Next Steps](#next-steps)

## Getting Started

### What is Python?
Python is a high-level, interpreted programming language known for its:
- Simple and readable syntax
- Versatility (web development, data science, AI, automation)
- Large community and extensive libraries
- Cross-platform compatibility

### Running Python Code
You can run Python code in several ways:
1. **Interactive mode**: Type `python` or `python3` in terminal
2. **Script files**: Save code in `.py` files and run with `python filename.py`
3. **Online interpreters**: Use platforms like Repl.it or CodePen

## Python Basics

### 1. Variables and Data Types

```python
# Variables (no need to declare type)
name = "Alice"
age = 25
height = 5.6
is_student = True

# Data types
print(type(name))      # <class 'str'>
print(type(age))       # <class 'int'>
print(type(height))    # <class 'float'>
print(type(is_student)) # <class 'bool'>
```

### 2. Basic Operations

```python
# Arithmetic operations
a = 10
b = 3

print(a + b)    # Addition: 13
print(a - b)    # Subtraction: 7
print(a * b)    # Multiplication: 30
print(a / b)    # Division: 3.333...
print(a // b)   # Floor division: 3
print(a % b)    # Modulo: 1
print(a ** b)   # Exponentiation: 1000

# String operations
first_name = "John"
last_name = "Doe"
full_name = first_name + " " + last_name  # Concatenation
print(full_name)  # John Doe

# String formatting
age = 25
print(f"My name is {first_name} and I'm {age} years old")
```

### 3. Input and Output

```python
# Getting input from user
name = input("What's your name? ")
age = int(input("How old are you? "))

# Output
print(f"Hello, {name}! You are {age} years old.")
```

## Control Structures

### 1. Conditional Statements (if/elif/else)

```python
# Basic if statement
age = 18
if age >= 18:
    print("You are an adult")
else:
    print("You are a minor")

# Multiple conditions
score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

print(f"Your grade is: {grade}")
```

### 2. Loops

```python
# For loop
fruits = ["apple", "banana", "orange"]
for fruit in fruits:
    print(f"I like {fruit}")

# Range function
for i in range(5):  # 0, 1, 2, 3, 4
    print(f"Number: {i}")

# While loop
count = 0
while count < 3:
    print(f"Count: {count}")
    count += 1
```

## Functions

### 1. Basic Functions

```python
# Define a function
def greet(name):
    return f"Hello, {name}!"

# Call the function
message = greet("Alice")
print(message)

# Function with multiple parameters
def add_numbers(a, b):
    return a + b

result = add_numbers(5, 3)
print(result)  # 8
```

### 2. Function with Default Parameters

```python
def greet_person(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet_person("Bob"))           # Hello, Bob!
print(greet_person("Bob", "Hi"))     # Hi, Bob!
```

## Data Structures

### 1. Lists

```python
# Create a list
numbers = [1, 2, 3, 4, 5]
fruits = ["apple", "banana", "orange"]

# Access elements
print(fruits[0])        # apple
print(fruits[-1])       # orange (last element)

# Modify elements
fruits[0] = "grape"
print(fruits)           # ['grape', 'banana', 'orange']

# List methods
fruits.append("kiwi")   # Add to end
fruits.insert(1, "mango")  # Insert at index
fruits.remove("banana") # Remove element
print(fruits)
```

### 2. Dictionaries

```python
# Create a dictionary
person = {
    "name": "Alice",
    "age": 25,
    "city": "New York"
}

# Access values
print(person["name"])   # Alice
print(person.get("age", "Unknown"))  # 25

# Modify dictionary
person["age"] = 26
person["job"] = "Developer"

# Dictionary methods
print(person.keys())    # dict_keys(['name', 'age', 'city', 'job'])
print(person.values())  # dict_values(['Alice', 26, 'New York', 'Developer'])
```

### 3. Tuples

```python
# Create a tuple (immutable)
coordinates = (10, 20)
colors = ("red", "green", "blue")

# Access elements
print(coordinates[0])   # 10
print(colors[1])        # green

# Tuple unpacking
x, y = coordinates
print(f"X: {x}, Y: {y}")
```

## File Handling

### 1. Reading Files

```python
# Read a file
try:
    with open("example.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("File not found!")
```

### 2. Writing Files

```python
# Write to a file
with open("output.txt", "w") as file:
    file.write("Hello, World!")
    file.write("\nThis is a new line")

# Append to a file
with open("output.txt", "a") as file:
    file.write("\nThis is appended content")
```

## Practice Projects

### Project 1: Calculator
Create a simple calculator that can perform basic operations.

### Project 2: To-Do List
Build a program to manage a to-do list with add, remove, and display functions.

### Project 3: Number Guessing Game
Create a game where the computer generates a random number and the user tries to guess it.

### Project 4: Text File Analyzer
Write a program that reads a text file and provides statistics (word count, character count, etc.).

## Next Steps

1. **Practice regularly**: Code every day, even if just for 15-30 minutes
2. **Build projects**: Apply what you learn in real projects
3. **Read other people's code**: Study open-source projects on GitHub
4. **Join communities**: Participate in Python forums and communities
5. **Learn libraries**: Explore popular libraries like NumPy, Pandas, Flask, Django
6. **Contribute to open source**: Start contributing to Python projects

## Resources

- **Official Python Documentation**: https://docs.python.org/
- **Python.org Tutorial**: https://docs.python.org/3/tutorial/
- **Real Python**: https://realpython.com/
- **Python Challenge**: http://www.pythonchallenge.com/
- **LeetCode**: https://leetcode.com/ (for coding practice)

Happy coding! 🚀