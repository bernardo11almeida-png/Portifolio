#!/usr/bin/env python3
"""
Python Control Structures - Lesson 2
if/elif/else statements and loops
"""

print("=== Python Control Structures - Lesson 2 ===")
print()

# 1. Conditional Statements
print("1. Conditional Statements (if/elif/else):")
print("-" * 40)

# Basic if statement
age = 18
print(f"Age: {age}")
if age >= 18:
    print("You are an adult")
else:
    print("You are a minor")
print()

# Multiple conditions
score = 85
print(f"Score: {score}")
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Your grade is: {grade}")
print()

# 2. For Loops
print("2. For Loops:")
print("-" * 20)

# Loop through a list
fruits = ["apple", "banana", "orange", "grape"]
print("Fruits in the list:")
for fruit in fruits:
    print(f"  - {fruit}")
print()

# Loop with range
print("Numbers from 0 to 4:")
for i in range(5):
    print(f"  Number: {i}")
print()

# Loop with range(start, stop, step)
print("Even numbers from 0 to 10:")
for i in range(0, 11, 2):
    print(f"  {i}")
print()

# 3. While Loops
print("3. While Loops:")
print("-" * 20)

# Basic while loop
count = 0
print("Counting from 0 to 4:")
while count < 5:
    print(f"  Count: {count}")
    count += 1
print()

# While loop with condition
number = 10
print(f"Starting with number: {number}")
while number > 0:
    print(f"  Number: {number}")
    number -= 2
print()

# 4. Loop Control Statements
print("4. Loop Control Statements:")
print("-" * 30)

# break statement
print("Numbers 1-10, stopping at 5:")
for i in range(1, 11):
    if i == 6:
        break
    print(f"  {i}")
print()

# continue statement
print("Numbers 1-10, skipping 5:")
for i in range(1, 11):
    if i == 5:
        continue
    print(f"  {i}")
print()

# 5. Nested Loops
print("5. Nested Loops:")
print("-" * 20)

print("Multiplication table (1-3):")
for i in range(1, 4):
    for j in range(1, 4):
        result = i * j
        print(f"  {i} x {j} = {result}")
    print()  # Empty line after each row
print()

# 6. Practical Example: Number Guessing Game Logic
print("6. Practical Example - Number Guessing Game Logic:")
print("-" * 50)

import random

# Generate a random number between 1 and 10
secret_number = random.randint(1, 10)
print(f"Secret number generated (between 1 and 10): {secret_number}")

# Simulate guesses
guesses = [3, 7, 5, 8, 2]
print("Simulating guesses:", guesses)

for guess in guesses:
    if guess == secret_number:
        print(f"  Guess {guess}: Correct! You win!")
        break
    elif guess < secret_number:
        print(f"  Guess {guess}: Too low!")
    else:
        print(f"  Guess {guess}: Too high!")
print()

print("=== End of Lesson 2 ===")
print("Try modifying the conditions and loops to see different outcomes!")