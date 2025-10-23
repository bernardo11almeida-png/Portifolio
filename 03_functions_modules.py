"""
PYTHON FUNCTIONS AND MODULES - LESSON 3
========================================
Learn how to organize and reuse your code!
"""

# ==========================================
# 1. BASIC FUNCTIONS
# ==========================================

print("=== Basic Functions ===")

# Define a simple function
def greet():
    print("Hello, World!")

# Call the function
greet()

# Function with parameters
def greet_person(name):
    print(f"Hello, {name}!")

greet_person("Alice")
greet_person("Bob")

# ==========================================
# 2. RETURN VALUES
# ==========================================

print("\n=== Return Values ===")

def add(a, b):
    return a + b

result = add(5, 3)
print(f"5 + 3 = {result}")

def multiply(a, b):
    return a * b

print(f"4 × 6 = {multiply(4, 6)}")

# ==========================================
# 3. DEFAULT PARAMETERS
# ==========================================

print("\n=== Default Parameters ===")

def greet_with_title(name, title="Mr."):
    print(f"Hello, {title} {name}!")

greet_with_title("Smith")
greet_with_title("Johnson", "Dr.")

# ==========================================
# 4. MULTIPLE RETURN VALUES
# ==========================================

print("\n=== Multiple Return Values ===")

def get_min_max(numbers):
    return min(numbers), max(numbers)

nums = [10, 5, 20, 15, 8]
minimum, maximum = get_min_max(nums)
print(f"List: {nums}")
print(f"Min: {minimum}, Max: {maximum}")

# ==========================================
# 5. *args and **kwargs
# ==========================================

print("\n=== Variable Arguments ===")

# *args - variable number of positional arguments
def sum_all(*args):
    total = 0
    for num in args:
        total += num
    return total

print(f"Sum of 1, 2, 3: {sum_all(1, 2, 3)}")
print(f"Sum of 1, 2, 3, 4, 5: {sum_all(1, 2, 3, 4, 5)}")

# **kwargs - variable number of keyword arguments
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print("\nPerson info:")
print_info(name="Alice", age=25, city="New York")

# ==========================================
# 6. LAMBDA FUNCTIONS (Anonymous)
# ==========================================

print("\n=== Lambda Functions ===")

# Regular function
def square(x):
    return x ** 2

# Lambda equivalent
square_lambda = lambda x: x ** 2

print(f"Square of 5: {square(5)}")
print(f"Square of 5 (lambda): {square_lambda(5)}")

# Lambda with multiple parameters
multiply = lambda x, y: x * y
print(f"3 × 4 = {multiply(3, 4)}")

# Using lambda with sorted()
people = [
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 30},
    {"name": "Charlie", "age": 20}
]
sorted_people = sorted(people, key=lambda person: person["age"])
print("\nPeople sorted by age:")
for person in sorted_people:
    print(f"  {person['name']}: {person['age']}")

# ==========================================
# 7. SCOPE (Local vs Global)
# ==========================================

print("\n=== Variable Scope ===")

global_var = "I'm global"

def test_scope():
    local_var = "I'm local"
    print(f"Inside function - Global: {global_var}")
    print(f"Inside function - Local: {local_var}")

test_scope()
print(f"Outside function - Global: {global_var}")
# print(local_var)  # This would cause an error!

# ==========================================
# 8. DOCSTRINGS
# ==========================================

print("\n=== Docstrings ===")

def calculate_area(length, width):
    """
    Calculate the area of a rectangle.
    
    Parameters:
        length (float): The length of the rectangle
        width (float): The width of the rectangle
    
    Returns:
        float: The area of the rectangle
    """
    return length * width

area = calculate_area(5, 3)
print(f"Area of rectangle (5×3): {area}")

# View the docstring
print(f"\nFunction documentation:\n{calculate_area.__doc__}")

# ==========================================
# 9. PRACTICAL EXAMPLES
# ==========================================

print("\n=== Practical Examples ===")

# Example 1: Temperature converter
def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit"""
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius"""
    return (fahrenheit - 32) * 5/9

print(f"25°C = {celsius_to_fahrenheit(25):.1f}°F")
print(f"77°F = {fahrenheit_to_celsius(77):.1f}°C")

# Example 2: Check if prime
def is_prime(n):
    """Check if a number is prime"""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

print(f"\nIs 17 prime? {is_prime(17)}")
print(f"Is 20 prime? {is_prime(20)}")

# Example 3: Fibonacci sequence
def fibonacci(n):
    """Generate first n Fibonacci numbers"""
    fib_list = []
    a, b = 0, 1
    for _ in range(n):
        fib_list.append(a)
        a, b = b, a + b
    return fib_list

print(f"\nFirst 10 Fibonacci numbers: {fibonacci(10)}")

# Example 4: Password validator
def is_valid_password(password):
    """
    Check if password meets requirements:
    - At least 8 characters
    - Contains at least one digit
    - Contains at least one uppercase letter
    """
    if len(password) < 8:
        return False, "Password must be at least 8 characters"
    
    has_digit = any(char.isdigit() for char in password)
    if not has_digit:
        return False, "Password must contain at least one digit"
    
    has_upper = any(char.isupper() for char in password)
    if not has_upper:
        return False, "Password must contain at least one uppercase letter"
    
    return True, "Password is valid"

passwords = ["short", "longbutnodigit", "longwith1digit", "GoodPass123"]
print("\nPassword validation:")
for pwd in passwords:
    valid, message = is_valid_password(pwd)
    print(f"  '{pwd}': {message}")

# ==========================================
# 10. IMPORTING MODULES
# ==========================================

print("\n=== Importing Modules ===")

import math
print(f"Pi: {math.pi}")
print(f"Square root of 16: {math.sqrt(16)}")

from random import randint, choice
print(f"Random number (1-10): {randint(1, 10)}")
print(f"Random fruit: {choice(['apple', 'banana', 'orange'])}")

from datetime import datetime
print(f"Current time: {datetime.now()}")

# ==========================================
# TRY IT YOURSELF!
# ==========================================

print("\n=== Practice Exercises ===")
print("1. Write a function to calculate the factorial of a number")
print("2. Create a function that returns the largest of three numbers")
print("3. Write a function to check if a string is a palindrome")
print("4. Create a function that counts vowels in a string")
print("\nSee the exercises file for solutions!")
