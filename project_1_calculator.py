#!/usr/bin/env python3
"""
Project 1: Simple Calculator
A basic calculator that can perform arithmetic operations
"""

def add(a, b):
    """Add two numbers"""
    return a + b

def subtract(a, b):
    """Subtract two numbers"""
    return a - b

def multiply(a, b):
    """Multiply two numbers"""
    return a * b

def divide(a, b):
    """Divide two numbers"""
    if b == 0:
        return "Error: Division by zero"
    return a / b

def calculator():
    """Main calculator function"""
    print("=== Simple Calculator ===")
    print("Operations available:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")
    
    while True:
        try:
            # Get operation choice
            choice = input("\nEnter your choice (1-5): ")
            
            if choice == "5":
                print("Thank you for using the calculator!")
                break
            
            # Get numbers
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            
            # Perform operation
            if choice == "1":
                result = add(num1, num2)
                print(f"{num1} + {num2} = {result}")
            elif choice == "2":
                result = subtract(num1, num2)
                print(f"{num1} - {num2} = {result}")
            elif choice == "3":
                result = multiply(num1, num2)
                print(f"{num1} * {num2} = {result}")
            elif choice == "4":
                result = divide(num1, num2)
                print(f"{num1} / {num2} = {result}")
            else:
                print("Invalid choice! Please enter 1-5.")
                
        except ValueError:
            print("Invalid input! Please enter valid numbers.")
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    calculator()