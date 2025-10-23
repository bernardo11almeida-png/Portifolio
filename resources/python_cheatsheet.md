# Python Cheat Sheet 📋

Quick reference for Python fundamentals!

## 📝 Variables & Data Types

```python
# Numbers
age = 25              # int
height = 5.9          # float
complex_num = 3 + 4j  # complex

# Strings
name = "Python"
message = 'Hello World'
multiline = """This is
a multiline string"""

# Booleans
is_true = True
is_false = False

# None
empty_value = None
```

## 🔢 Operators

### Arithmetic
```python
+    # Addition
-    # Subtraction
*    # Multiplication
/    # Division
//   # Floor division
%    # Modulus
**   # Exponentiation
```

### Comparison
```python
==   # Equal
!=   # Not equal
<    # Less than
>    # Greater than
<=   # Less than or equal
>=   # Greater than or equal
```

### Logical
```python
and  # Logical AND
or   # Logical OR
not  # Logical NOT
```

## 🔀 Control Flow

### If Statements
```python
if condition:
    # code
elif another_condition:
    # code
else:
    # code
```

### Loops
```python
# For loop
for item in iterable:
    # code

# While loop
while condition:
    # code

# Break and continue
for i in range(10):
    if i == 5:
        break     # Exit loop
    if i == 3:
        continue  # Skip iteration
```

## 📚 Data Structures

### Lists
```python
fruits = ["apple", "banana", "orange"]
fruits.append("grape")      # Add item
fruits.remove("banana")     # Remove item
fruits[0]                   # Access by index
len(fruits)                 # Length
```

### Dictionaries
```python
person = {"name": "John", "age": 30}
person["name"]              # Access value
person["city"] = "NYC"      # Add key-value
del person["age"]           # Delete key
person.keys()               # Get keys
person.values()             # Get values
```

### Tuples
```python
coordinates = (10, 20)      # Immutable
x, y = coordinates          # Unpacking
```

### Sets
```python
numbers = {1, 2, 3, 4}      # Unique values
numbers.add(5)              # Add item
numbers.remove(2)           # Remove item
```

## 🔧 Functions

```python
def function_name(parameter1, parameter2="default"):
    """Docstring describing the function"""
    # code here
    return result

# Call function
result = function_name("value1", "value2")
```

## 📁 File Operations

```python
# Read file
with open("file.txt", "r") as file:
    content = file.read()

# Write file
with open("file.txt", "w") as file:
    file.write("Hello World")
```

## 🚨 Error Handling

```python
try:
    # code that might fail
    result = 10 / 0
except ZeroDivisionError:
    # handle specific error
    print("Cannot divide by zero!")
except Exception as e:
    # handle any other error
    print(f"An error occurred: {e}")
finally:
    # always runs
    print("Cleanup code")
```

## 📦 Modules

```python
# Import entire module
import math
result = math.sqrt(16)

# Import specific function
from math import sqrt
result = sqrt(16)

# Import with alias
import numpy as np
array = np.array([1, 2, 3])
```

## 🎨 String Formatting

```python
name = "Python"
age = 30

# f-strings (recommended)
message = f"Hello {name}, you are {age} years old"

# .format() method
message = "Hello {}, you are {} years old".format(name, age)

# % formatting (older)
message = "Hello %s, you are %d years old" % (name, age)
```

## 🔍 List Comprehensions

```python
# Basic list comprehension
squares = [x**2 for x in range(10)]

# With condition
even_squares = [x**2 for x in range(10) if x % 2 == 0]

# Dictionary comprehension
square_dict = {x: x**2 for x in range(5)}
```

## 🐍 Pythonic Tips

```python
# Multiple assignment
a, b, c = 1, 2, 3

# Swap variables
a, b = b, a

# Check if item in list
if "apple" in fruits:
    print("Found apple!")

# Enumerate for index and value
for i, fruit in enumerate(fruits):
    print(f"{i}: {fruit}")

# Zip for parallel iteration
names = ["Alice", "Bob"]
ages = [25, 30]
for name, age in zip(names, ages):
    print(f"{name} is {age} years old")
```

## 🎯 Common Functions

```python
len(obj)           # Length
type(obj)          # Type
str(obj)           # Convert to string
int(obj)           # Convert to integer
float(obj)         # Convert to float
input("prompt")    # Get user input
print("text")      # Print output
range(start, stop) # Generate numbers
sorted(iterable)   # Sort items
reversed(iterable) # Reverse items
```

---

💡 **Remember**: Practice makes perfect! Try writing code every day, even if it's just for 15 minutes.