"""
Lesson 2: Control Flow
======================

Learn how to make decisions and repeat actions in Python!
"""

print("🔀 CONTROL FLOW IN PYTHON")
print("=" * 30)

# 1. CONDITIONAL STATEMENTS (if/elif/else)
print("\n🤔 CONDITIONAL STATEMENTS")
print("-" * 25)

age = 18
print(f"Age: {age}")

# Basic if statement
if age >= 18:
    print("✅ You are an adult!")
else:
    print("❌ You are a minor.")

# Multiple conditions with elif
score = 85
print(f"\nTest Score: {score}")

if score >= 90:
    grade = "A"
    print("🌟 Excellent!")
elif score >= 80:
    grade = "B"
    print("👍 Good job!")
elif score >= 70:
    grade = "C"
    print("👌 Not bad!")
elif score >= 60:
    grade = "D"
    print("😐 You passed.")
else:
    grade = "F"
    print("😞 Better luck next time.")

print(f"Your grade: {grade}")

# Logical operators
print("\n🔗 LOGICAL OPERATORS")
print("-" * 20)

temperature = 25
is_sunny = True
has_umbrella = False

print(f"Temperature: {temperature}°C")
print(f"Sunny: {is_sunny}")
print(f"Has umbrella: {has_umbrella}")

# AND operator
if temperature > 20 and is_sunny:
    print("🌞 Perfect weather for a picnic!")

# OR operator
if temperature < 10 or not is_sunny:
    print("🏠 Maybe stay inside today.")

# NOT operator
if not has_umbrella and not is_sunny:
    print("☔ You might get wet!")

# 2. LOOPS
print("\n🔄 LOOPS")
print("-" * 10)

# FOR LOOPS
print("\n📋 For Loops:")
print("-" * 15)

# Loop through numbers
print("Counting to 5:")
for i in range(1, 6):
    print(f"  {i}")

# Loop through a list
fruits = ["apple", "banana", "orange", "grape"]
print("\nFruits in my basket:")
for fruit in fruits:
    print(f"  🍎 {fruit}")

# Loop with index
print("\nFruits with index:")
for index, fruit in enumerate(fruits):
    print(f"  {index + 1}. {fruit}")

# WHILE LOOPS
print("\n🔁 While Loops:")
print("-" * 15)

# Countdown
countdown = 5
print("Rocket launch countdown:")
while countdown > 0:
    print(f"  {countdown}...")
    countdown -= 1
print("  🚀 Blast off!")

# User input simulation (normally you'd use input())
attempts = 0
max_attempts = 3
correct_password = "python123"
user_password = "wrong"  # Simulating wrong password

print(f"\nPassword attempts (max {max_attempts}):")
while attempts < max_attempts and user_password != correct_password:
    attempts += 1
    print(f"  Attempt {attempts}: {user_password}")
    if user_password != correct_password:
        print("  ❌ Wrong password!")
        # In real code: user_password = input("Try again: ")
        if attempts == 1:
            user_password = "stillwrong"
        elif attempts == 2:
            user_password = "python123"  # Correct on 3rd try

if user_password == correct_password:
    print("  ✅ Access granted!")
else:
    print("  🚫 Access denied!")

# 3. BREAK AND CONTINUE
print("\n⏹️ BREAK AND CONTINUE")
print("-" * 25)

# BREAK - exits the loop
print("Finding first even number:")
numbers = [1, 3, 7, 8, 9, 10, 11]
for num in numbers:
    print(f"  Checking {num}...")
    if num % 2 == 0:
        print(f"  ✅ Found even number: {num}")
        break
    print(f"  ❌ {num} is odd")

# CONTINUE - skips to next iteration
print("\nPrinting only positive numbers:")
numbers = [-2, -1, 0, 1, 2, 3, -4, 5]
for num in numbers:
    if num <= 0:
        continue  # Skip negative numbers and zero
    print(f"  ✅ Positive: {num}")

# 4. NESTED LOOPS
print("\n🔄🔄 NESTED LOOPS")
print("-" * 20)

print("Multiplication table (3x3):")
for i in range(1, 4):
    for j in range(1, 4):
        result = i * j
        print(f"  {i} × {j} = {result}")
    print()  # Empty line after each row

# 5. PRACTICAL EXAMPLES
print("\n💡 PRACTICAL EXAMPLES")
print("-" * 22)

# Example 1: Number guessing game simulation
import random
secret_number = random.randint(1, 10)
guesses = [3, 7, secret_number]  # Simulated guesses
attempts = 0

print(f"🎯 Number Guessing Game (1-10)")
print(f"Secret number is: {secret_number}")
for guess in guesses:
    attempts += 1
    print(f"Attempt {attempts}: Guessing {guess}")
    
    if guess == secret_number:
        print(f"🎉 Congratulations! You found it in {attempts} attempts!")
        break
    elif guess < secret_number:
        print("📈 Too low!")
    else:
        print("📉 Too high!")

# Example 2: Grade calculator
print(f"\n📊 Grade Calculator")
grades = [85, 92, 78, 96, 88]
total = 0
count = 0

print("Grades:", grades)
for grade in grades:
    total += grade
    count += 1

average = total / count
print(f"Average: {average:.1f}")

if average >= 90:
    letter_grade = "A"
elif average >= 80:
    letter_grade = "B"
elif average >= 70:
    letter_grade = "C"
else:
    letter_grade = "F"

print(f"Letter Grade: {letter_grade}")

print("\n🎉 Great job completing Lesson 2!")
print("Next: Try the exercises in exercises/02_control_flow_exercises.py")