"""
PYTHON EXERCISES
================
Practice makes perfect! Try these exercises to improve your skills.
Solutions are provided at the bottom.
"""

print("=" * 60)
print("PYTHON PRACTICE EXERCISES")
print("=" * 60)

# ==========================================
# BEGINNER EXERCISES
# ==========================================

print("\n--- BEGINNER EXERCISES ---\n")

# Exercise 1: Hello with your name
print("Exercise 1: Print your name")
# TODO: Create a variable with your name and print "Hello, [your name]!"
# Your code here:


# Exercise 2: Simple calculator
print("\nExercise 2: Calculate the sum of two numbers")
# TODO: Create two variables with numbers and print their sum
# Your code here:


# Exercise 3: Temperature converter
print("\nExercise 3: Convert 20 Celsius to Fahrenheit")
# TODO: Formula: F = (C × 9/5) + 32
# Your code here:


# Exercise 4: String manipulation
print("\nExercise 4: Reverse your name")
# TODO: Take your name and print it backwards (hint: use slicing [::-1])
# Your code here:


# Exercise 5: List operations
print("\nExercise 5: Create a list of 5 numbers and print the middle one")
# TODO: Create a list and access the middle element
# Your code here:


# ==========================================
# INTERMEDIATE EXERCISES
# ==========================================

print("\n--- INTERMEDIATE EXERCISES ---\n")

# Exercise 6: Even or Odd
print("Exercise 6: Check if a number is even or odd")
# TODO: Write code that checks if a number is even or odd
# Your code here:


# Exercise 7: FizzBuzz
print("\nExercise 7: FizzBuzz (1-20)")
# TODO: Print numbers 1-20, but:
#   - Print "Fizz" for multiples of 3
#   - Print "Buzz" for multiples of 5
#   - Print "FizzBuzz" for multiples of both
# Your code here:


# Exercise 8: Count vowels
print("\nExercise 8: Count vowels in a string")
# TODO: Count how many vowels (a,e,i,o,u) are in the string "Hello World"
# Your code here:


# Exercise 9: Find maximum
print("\nExercise 9: Find the largest number")
# TODO: Find the largest number in the list [45, 23, 67, 89, 12, 90, 34]
# Your code here:


# Exercise 10: Sum of list
print("\nExercise 10: Calculate sum of all even numbers from 1 to 50")
# TODO: Use a loop to sum all even numbers between 1 and 50
# Your code here:


# ==========================================
# ADVANCED EXERCISES
# ==========================================

print("\n--- ADVANCED EXERCISES ---\n")

# Exercise 11: Palindrome checker
print("Exercise 11: Check if a word is a palindrome")
# TODO: Check if "racecar" and "hello" are palindromes
# Your code here:


# Exercise 12: List comprehension
print("\nExercise 12: Create a list of squares")
# TODO: Use list comprehension to create squares of numbers 1-10
# Your code here:


# Exercise 13: Dictionary manipulation
print("\nExercise 13: Count word frequency")
# TODO: Count how many times each word appears in "hello world hello python world"
# Hint: Use a dictionary
# Your code here:


# Exercise 14: Function - Factorial
print("\nExercise 14: Write a function to calculate factorial")
# TODO: Write a function factorial(n) that returns n!
# Example: factorial(5) = 5 × 4 × 3 × 2 × 1 = 120
# Your code here:


# Exercise 15: Prime numbers
print("\nExercise 15: Find all prime numbers between 1 and 50")
# TODO: Create a list of all prime numbers from 1 to 50
# Your code here:


# ==========================================
# CHALLENGE EXERCISES
# ==========================================

print("\n--- CHALLENGE EXERCISES ---\n")

# Exercise 16: Fibonacci
print("Exercise 16: Generate first 15 Fibonacci numbers")
# TODO: Fibonacci sequence: 0, 1, 1, 2, 3, 5, 8, 13...
# Your code here:


# Exercise 17: Anagram checker
print("\nExercise 17: Check if two words are anagrams")
# TODO: Check if "listen" and "silent" are anagrams
# Your code here:


# Exercise 18: Number guessing game
print("\nExercise 18: Create a simple number guessing game")
# TODO: Generate a random number and let the user guess it
# Give hints if the guess is too high or too low
# Your code here:


print("\n" + "=" * 60)
print("SOLUTIONS BELOW - Try the exercises first!")
print("=" * 60)

# ==========================================
# SOLUTIONS
# ==========================================

print("\n\n\n--- SOLUTIONS ---\n")

# Solution 1
print("Solution 1:")
name = "Alice"
print(f"Hello, {name}!")

# Solution 2
print("\nSolution 2:")
num1 = 15
num2 = 27
print(f"Sum: {num1 + num2}")

# Solution 3
print("\nSolution 3:")
celsius = 20
fahrenheit = (celsius * 9/5) + 32
print(f"{celsius}°C = {fahrenheit}°F")

# Solution 4
print("\nSolution 4:")
name = "Alice"
reversed_name = name[::-1]
print(f"Reversed: {reversed_name}")

# Solution 5
print("\nSolution 5:")
numbers = [10, 20, 30, 40, 50]
middle = numbers[len(numbers) // 2]
print(f"Middle number: {middle}")

# Solution 6
print("\nSolution 6:")
number = 42
if number % 2 == 0:
    print(f"{number} is even")
else:
    print(f"{number} is odd")

# Solution 7
print("\nSolution 7:")
for i in range(1, 21):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz", end=" ")
    elif i % 3 == 0:
        print("Fizz", end=" ")
    elif i % 5 == 0:
        print("Buzz", end=" ")
    else:
        print(i, end=" ")
print()

# Solution 8
print("\nSolution 8:")
text = "Hello World"
vowels = "aeiouAEIOU"
count = sum(1 for char in text if char in vowels)
print(f"Number of vowels in '{text}': {count}")

# Solution 9
print("\nSolution 9:")
numbers = [45, 23, 67, 89, 12, 90, 34]
max_num = max(numbers)
print(f"Largest number: {max_num}")

# Solution 10
print("\nSolution 10:")
total = sum(i for i in range(1, 51) if i % 2 == 0)
print(f"Sum of even numbers 1-50: {total}")

# Solution 11
print("\nSolution 11:")
def is_palindrome(word):
    return word == word[::-1]

print(f"'racecar' is palindrome: {is_palindrome('racecar')}")
print(f"'hello' is palindrome: {is_palindrome('hello')}")

# Solution 12
print("\nSolution 12:")
squares = [x**2 for x in range(1, 11)]
print(f"Squares: {squares}")

# Solution 13
print("\nSolution 13:")
text = "hello world hello python world"
words = text.split()
word_count = {}
for word in words:
    word_count[word] = word_count.get(word, 0) + 1
print(f"Word frequency: {word_count}")

# Solution 14
print("\nSolution 14:")
def factorial(n):
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

print(f"Factorial of 5: {factorial(5)}")
print(f"Factorial of 7: {factorial(7)}")

# Solution 15
print("\nSolution 15:")
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

primes = [n for n in range(1, 51) if is_prime(n)]
print(f"Prime numbers 1-50: {primes}")

# Solution 16
print("\nSolution 16:")
def fibonacci(n):
    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[-1] + fib[-2])
    return fib[:n]

print(f"First 15 Fibonacci numbers: {fibonacci(15)}")

# Solution 17
print("\nSolution 17:")
def are_anagrams(word1, word2):
    return sorted(word1.lower()) == sorted(word2.lower())

print(f"'listen' and 'silent' are anagrams: {are_anagrams('listen', 'silent')}")
print(f"'hello' and 'world' are anagrams: {are_anagrams('hello', 'world')}")

# Solution 18
print("\nSolution 18:")
print("Number guessing game code:")
print("""
import random

secret_number = random.randint(1, 100)
attempts = 0
max_attempts = 10

print("I'm thinking of a number between 1 and 100!")
print(f"You have {max_attempts} attempts.")

while attempts < max_attempts:
    guess = int(input("Enter your guess: "))
    attempts += 1
    
    if guess == secret_number:
        print(f"Congratulations! You found it in {attempts} attempts!")
        break
    elif guess < secret_number:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
    
    print(f"Attempts remaining: {max_attempts - attempts}")
else:
    print(f"Game over! The number was {secret_number}")
""")

print("\n" + "=" * 60)
print("Great job working through these exercises!")
print("Keep practicing to improve your Python skills!")
print("=" * 60)
