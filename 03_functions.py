#!/usr/bin/env python3
"""
Python Functions - Lesson 3
Creating and using functions
"""

print("=== Python Functions - Lesson 3 ===")
print()

# 1. Basic Functions
print("1. Basic Functions:")
print("-" * 20)

def greet(name):
    """Function to greet a person"""
    return f"Hello, {name}!"

# Call the function
message = greet("Alice")
print(message)
print()

def add_numbers(a, b):
    """Function to add two numbers"""
    return a + b

result = add_numbers(5, 3)
print(f"5 + 3 = {result}")
print()

# 2. Functions with Multiple Parameters
print("2. Functions with Multiple Parameters:")
print("-" * 40)

def calculate_area(length, width):
    """Calculate the area of a rectangle"""
    return length * width

area = calculate_area(5, 3)
print(f"Area of rectangle (5x3): {area}")
print()

def create_full_name(first, last, middle=""):
    """Create a full name with optional middle name"""
    if middle:
        return f"{first} {middle} {last}"
    else:
        return f"{first} {last}"

name1 = create_full_name("John", "Doe")
name2 = create_full_name("Jane", "Smith", "Marie")
print(f"Name without middle: {name1}")
print(f"Name with middle: {name2}")
print()

# 3. Functions with Default Parameters
print("3. Functions with Default Parameters:")
print("-" * 40)

def greet_person(name, greeting="Hello", punctuation="!"):
    """Greet a person with customizable greeting"""
    return f"{greeting}, {name}{punctuation}"

print(greet_person("Bob"))                    # Uses defaults
print(greet_person("Bob", "Hi"))              # Custom greeting
print(greet_person("Bob", "Good morning", "."))  # Custom everything
print()

# 4. Functions that Return Multiple Values
print("4. Functions that Return Multiple Values:")
print("-" * 45)

def get_name_parts(full_name):
    """Split a full name into first and last name"""
    parts = full_name.split()
    first = parts[0] if parts else ""
    last = parts[-1] if len(parts) > 1 else ""
    return first, last

first, last = get_name_parts("John Doe")
print(f"First name: {first}")
print(f"Last name: {last}")
print()

# 5. Functions with Variable Arguments
print("5. Functions with Variable Arguments:")
print("-" * 40)

def sum_numbers(*numbers):
    """Sum any number of arguments"""
    total = 0
    for num in numbers:
        total += num
    return total

print(f"Sum of 1, 2, 3: {sum_numbers(1, 2, 3)}")
print(f"Sum of 1, 2, 3, 4, 5: {sum_numbers(1, 2, 3, 4, 5)}")
print()

def create_profile(name, **info):
    """Create a profile with any additional information"""
    profile = {"name": name}
    profile.update(info)
    return profile

profile = create_profile("Alice", age=25, city="New York", job="Developer")
print("Profile:", profile)
print()

# 6. Lambda Functions (Anonymous Functions)
print("6. Lambda Functions:")
print("-" * 25)

# Simple lambda function
square = lambda x: x ** 2
print(f"Square of 5: {square(5)}")

# Lambda with multiple parameters
add = lambda x, y: x + y
print(f"5 + 3 = {add(5, 3)}")

# Using lambda with built-in functions
numbers = [1, 2, 3, 4, 5]
squared_numbers = list(map(lambda x: x ** 2, numbers))
print(f"Original numbers: {numbers}")
print(f"Squared numbers: {squared_numbers}")
print()

# 7. Recursive Functions
print("7. Recursive Functions:")
print("-" * 25)

def factorial(n):
    """Calculate factorial using recursion"""
    if n <= 1:
        return 1
    else:
        return n * factorial(n - 1)

print(f"Factorial of 5: {factorial(5)}")
print(f"Factorial of 3: {factorial(3)}")
print()

def fibonacci(n):
    """Calculate Fibonacci number using recursion"""
    if n <= 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

print("Fibonacci sequence (first 8 numbers):")
for i in range(8):
    print(f"  F({i}) = {fibonacci(i)}")
print()

# 8. Practical Example: Calculator Functions
print("8. Practical Example - Calculator Functions:")
print("-" * 45)

def calculator(operation, a, b):
    """Simple calculator function"""
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b != 0:
            return a / b
        else:
            return "Error: Division by zero"
    else:
        return "Error: Invalid operation"

# Test the calculator
print(f"10 + 5 = {calculator('add', 10, 5)}")
print(f"10 - 5 = {calculator('subtract', 10, 5)}")
print(f"10 * 5 = {calculator('multiply', 10, 5)}")
print(f"10 / 5 = {calculator('divide', 10, 5)}")
print(f"10 / 0 = {calculator('divide', 10, 0)}")
print()

print("=== End of Lesson 3 ===")
print("Try creating your own functions and experiment with different parameters!")