"""
Lesson 1: Python Basics
========================

Welcome to your first Python lesson! 
Let's start with the fundamentals.
"""

# 1. COMMENTS
# This is a single-line comment
"""
This is a multi-line comment
You can write multiple lines here
"""

print("🐍 Welcome to Python!")
print("=" * 30)

# 2. VARIABLES AND DATA TYPES
print("\n📦 VARIABLES AND DATA TYPES")
print("-" * 30)

# Numbers
age = 25
height = 5.9
print(f"Age: {age} (type: {type(age)})")
print(f"Height: {height} (type: {type(height)})")

# Strings
name = "Python Learner"
greeting = 'Hello, World!'
print(f"Name: {name} (type: {type(name)})")
print(f"Greeting: {greeting}")

# Booleans
is_learning = True
is_expert = False
print(f"Learning: {is_learning} (type: {type(is_learning)})")
print(f"Expert: {is_expert}")

# 3. BASIC OPERATIONS
print("\n🔢 BASIC OPERATIONS")
print("-" * 20)

# Arithmetic
a = 10
b = 3
print(f"Addition: {a} + {b} = {a + b}")
print(f"Subtraction: {a} - {b} = {a - b}")
print(f"Multiplication: {a} * {b} = {a * b}")
print(f"Division: {a} / {b} = {a / b}")
print(f"Floor Division: {a} // {b} = {a // b}")
print(f"Modulus: {a} % {b} = {a % b}")
print(f"Exponentiation: {a} ** {b} = {a ** b}")

# String operations
first_name = "Python"
last_name = "Programmer"
full_name = first_name + " " + last_name
print(f"\nString concatenation: {full_name}")
print(f"String repetition: {'Python! ' * 3}")

# 4. INPUT FROM USER
print("\n💬 USER INPUT")
print("-" * 15)
print("Let's get some input from you!")

# Uncomment these lines to try interactive input:
# user_name = input("What's your name? ")
# user_age = int(input("What's your age? "))
# print(f"Hello {user_name}! You are {user_age} years old.")

# For now, let's simulate:
user_name = "Student"
user_age = 20
print(f"Hello {user_name}! You are {user_age} years old.")

# 5. STRING FORMATTING
print("\n🎨 STRING FORMATTING")
print("-" * 20)

# Different ways to format strings
score = 95
subject = "Python"

# Method 1: f-strings (recommended)
message1 = f"You scored {score}% in {subject}!"

# Method 2: .format()
message2 = "You scored {}% in {}!".format(score, subject)

# Method 3: % formatting (older style)
message3 = "You scored %d%% in %s!" % (score, subject)

print("f-string:", message1)
print(".format():", message2)
print("% formatting:", message3)

print("\n🎉 Great job completing Lesson 1!")
print("Next: Try the exercises in exercises/01_basics_exercises.py")