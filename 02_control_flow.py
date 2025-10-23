"""
PYTHON CONTROL FLOW - LESSON 2
===============================
Learn how to control the flow of your programs!
"""

# ==========================================
# 1. IF STATEMENTS
# ==========================================

print("=== If Statements ===")

age = 18

if age >= 18:
    print("You are an adult!")
else:
    print("You are a minor.")

# Multiple conditions
temperature = 25

if temperature > 30:
    print("It's hot outside!")
elif temperature > 20:
    print("The weather is nice.")
elif temperature > 10:
    print("It's a bit cool.")
else:
    print("It's cold!")

# ==========================================
# 2. COMPARISON OPERATORS
# ==========================================

print("\n=== Comparison Operators ===")

x = 5
y = 10

print(f"{x} == {y}: {x == y}")   # Equal to
print(f"{x} != {y}: {x != y}")   # Not equal to
print(f"{x} < {y}: {x < y}")     # Less than
print(f"{x} > {y}: {x > y}")     # Greater than
print(f"{x} <= {y}: {x <= y}")   # Less than or equal
print(f"{x} >= {y}: {x >= y}")   # Greater than or equal

# ==========================================
# 3. LOGICAL OPERATORS
# ==========================================

print("\n=== Logical Operators ===")

has_ticket = True
has_id = True

if has_ticket and has_id:
    print("You can enter the concert!")

is_weekend = False
is_holiday = True

if is_weekend or is_holiday:
    print("You don't have to work today!")

is_raining = False
if not is_raining:
    print("You don't need an umbrella!")

# ==========================================
# 4. FOR LOOPS
# ==========================================

print("\n=== For Loops ===")

# Loop through a list
fruits = ["apple", "banana", "cherry"]
print("Fruits:")
for fruit in fruits:
    print(f"  - {fruit}")

# Loop through a range
print("\nCounting from 1 to 5:")
for i in range(1, 6):
    print(i, end=" ")
print()

# Loop with index
print("\nFruits with index:")
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# ==========================================
# 5. WHILE LOOPS
# ==========================================

print("\n=== While Loops ===")

count = 1
print("Counting to 5 with while loop:")
while count <= 5:
    print(count, end=" ")
    count += 1
print()

# ==========================================
# 6. BREAK AND CONTINUE
# ==========================================

print("\n=== Break and Continue ===")

# Break - exits the loop
print("Finding first number divisible by 7:")
for num in range(1, 30):
    if num % 7 == 0:
        print(f"Found it: {num}")
        break

# Continue - skips to next iteration
print("\nOdd numbers from 1 to 10:")
for num in range(1, 11):
    if num % 2 == 0:
        continue
    print(num, end=" ")
print()

# ==========================================
# 7. NESTED LOOPS
# ==========================================

print("\n=== Nested Loops ===")

print("Multiplication table (3x3):")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} × {j} = {i*j}", end="  ")
    print()

# ==========================================
# 8. LIST COMPREHENSION (Advanced)
# ==========================================

print("\n=== List Comprehension ===")

# Create a list of squares
squares = [x**2 for x in range(1, 6)]
print(f"Squares: {squares}")

# Filter even numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = [x for x in numbers if x % 2 == 0]
print(f"Even numbers: {even_numbers}")

# ==========================================
# PRACTICAL EXAMPLES
# ==========================================

print("\n=== Practical Examples ===")

# Example 1: Grade calculator
score = 85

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

print(f"Score {score} = Grade {grade}")

# Example 2: Sum of numbers
total = 0
for num in range(1, 11):
    total += num
print(f"Sum of 1 to 10: {total}")

# Example 3: Find maximum in list
numbers = [23, 45, 12, 78, 34, 90, 56]
max_num = numbers[0]
for num in numbers:
    if num > max_num:
        max_num = num
print(f"Maximum number: {max_num}")

# ==========================================
# TRY IT YOURSELF!
# ==========================================

print("\n=== Practice Exercises ===")
print("1. Write a program to check if a number is positive, negative, or zero")
print("2. Print all numbers from 1 to 20 that are divisible by 3")
print("3. Create a list of all even numbers from 1 to 50")
print("4. Write a program to find the factorial of a number")
print("\nSee the exercises file for more challenges!")
