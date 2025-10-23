"""
Exercise 1: Python Basics Practice
==================================

Complete these exercises to practice what you learned in Lesson 1.
Try to solve each problem, then check your answers at the bottom.
"""

print("🏋️ PYTHON BASICS EXERCISES")
print("=" * 30)

# EXERCISE 1: Variables and Types
print("\n📝 Exercise 1: Create Variables")
print("-" * 30)
"""
Create variables for the following:
- Your favorite number (integer)
- Your favorite color (string)
- Whether you like pizza (boolean)
- Your height in meters (float)

Then print each variable with its type.
"""

# YOUR CODE HERE:
# favorite_number = 
# favorite_color = 
# likes_pizza = 
# height_meters = 

# Print them (uncomment and complete):
# print(f"Favorite number: {favorite_number} (type: {type(favorite_number)})")
# ... add the rest


# EXERCISE 2: Basic Math
print("\n🧮 Exercise 2: Calculator")
print("-" * 25)
"""
Create a simple calculator:
- Ask for two numbers (you can hardcode them for now)
- Perform all basic operations (+, -, *, /, //, %, **)
- Display the results in a nice format
"""

# YOUR CODE HERE:
num1 = 15
num2 = 4

# Calculate and print results:
# addition = 
# subtraction = 
# ... complete the rest


# EXERCISE 3: String Manipulation
print("\n📝 Exercise 3: String Fun")
print("-" * 25)
"""
Given these variables:
- first_word = "Python"
- second_word = "Programming"

Create and print:
1. Both words combined with a space
2. Both words combined with " is awesome!"
3. The first word repeated 3 times
4. The length of the combined string
"""

first_word = "Python"
second_word = "Programming"

# YOUR CODE HERE:


# EXERCISE 4: Personal Info Card
print("\n🆔 Exercise 4: Info Card")
print("-" * 25)
"""
Create variables for:
- name, age, city, hobby

Then create a formatted "business card" using f-strings that looks like:
┌─────────────────────────┐
│ Name: John Doe          │
│ Age: 25                 │
│ City: New York          │
│ Hobby: Coding           │
└─────────────────────────┘
"""

# YOUR CODE HERE:


# EXERCISE 5: Temperature Converter
print("\n🌡️ Exercise 5: Temperature Converter")
print("-" * 35)
"""
Convert temperatures:
- Convert 25°C to Fahrenheit: F = (C * 9/5) + 32
- Convert 77°F to Celsius: C = (F - 32) * 5/9

Print the results in a nice format.
"""

# YOUR CODE HERE:


print("\n" + "="*50)
print("🎯 CHALLENGE: Mini Story Generator")
print("="*50)
"""
CHALLENGE: Create a mini story using variables!

Use these variables to create a fun story:
- hero_name = "Alex"
- magical_item = "golden sword"
- monster = "dragon"
- location = "enchanted forest"

Create a short adventure story using f-strings!
"""

# YOUR CODE HERE:


print("\n🎉 Exercises completed! Check your solutions below.")
print("="*50)

# SOLUTIONS (Don't peek until you've tried!)
print("\n🔍 SOLUTIONS:")
print("-" * 15)

print("""
EXERCISE 1 SOLUTION:
favorite_number = 42
favorite_color = "blue"
likes_pizza = True
height_meters = 1.75

print(f"Favorite number: {favorite_number} (type: {type(favorite_number)})")
print(f"Favorite color: {favorite_color} (type: {type(favorite_color)})")
print(f"Likes pizza: {likes_pizza} (type: {type(likes_pizza)})")
print(f"Height: {height_meters} (type: {type(height_meters)})")

EXERCISE 2 SOLUTION:
num1, num2 = 15, 4
print(f"{num1} + {num2} = {num1 + num2}")
print(f"{num1} - {num2} = {num1 - num2}")
print(f"{num1} * {num2} = {num1 * num2}")
print(f"{num1} / {num2} = {num1 / num2}")
print(f"{num1} // {num2} = {num1 // num2}")
print(f"{num1} % {num2} = {num1 % num2}")
print(f"{num1} ** {num2} = {num1 ** num2}")

EXERCISE 3 SOLUTION:
combined = first_word + " " + second_word
awesome = combined + " is awesome!"
repeated = first_word * 3
length = len(combined)

print(f"Combined: {combined}")
print(f"Awesome: {awesome}")
print(f"Repeated: {repeated}")
print(f"Length: {length}")
""")