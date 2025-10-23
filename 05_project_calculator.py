"""
BEGINNER PROJECT: ADVANCED CALCULATOR
======================================
This project demonstrates how to build a complete Python application
using everything you've learned!

Features:
- Basic arithmetic operations
- Scientific calculations
- History tracking
- User-friendly menu system
"""

import math

# ==========================================
# CALCULATOR FUNCTIONS
# ==========================================

def add(a, b):
    """Add two numbers"""
    return a + b

def subtract(a, b):
    """Subtract b from a"""
    return a - b

def multiply(a, b):
    """Multiply two numbers"""
    return a * b

def divide(a, b):
    """Divide a by b"""
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b

def power(a, b):
    """Raise a to the power of b"""
    return a ** b

def square_root(a):
    """Calculate square root"""
    if a < 0:
        return "Error: Cannot calculate square root of negative number"
    return math.sqrt(a)

def percentage(a, b):
    """Calculate a% of b"""
    return (a / 100) * b

# ==========================================
# HISTORY MANAGEMENT
# ==========================================

calculation_history = []

def add_to_history(calculation):
    """Add a calculation to history"""
    calculation_history.append(calculation)

def show_history():
    """Display calculation history"""
    if not calculation_history:
        print("\n📊 History is empty!")
        return
    
    print("\n📊 Calculation History:")
    print("-" * 50)
    for i, calc in enumerate(calculation_history, 1):
        print(f"{i}. {calc}")
    print("-" * 50)

def clear_history():
    """Clear all history"""
    calculation_history.clear()
    print("\n✅ History cleared!")

# ==========================================
# UTILITY FUNCTIONS
# ==========================================

def get_number(prompt):
    """Get a valid number from user"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("❌ Invalid input! Please enter a valid number.")

def display_menu():
    """Display the calculator menu"""
    print("\n" + "=" * 50)
    print("🔢 ADVANCED CALCULATOR")
    print("=" * 50)
    print("Basic Operations:")
    print("  1. Addition (+)")
    print("  2. Subtraction (-)")
    print("  3. Multiplication (×)")
    print("  4. Division (÷)")
    print("\nAdvanced Operations:")
    print("  5. Power (^)")
    print("  6. Square Root (√)")
    print("  7. Percentage (%)")
    print("\nUtilities:")
    print("  8. View History")
    print("  9. Clear History")
    print("  0. Exit")
    print("=" * 50)

# ==========================================
# MAIN CALCULATOR LOGIC
# ==========================================

def calculator():
    """Main calculator function"""
    print("\n🎉 Welcome to the Advanced Calculator!")
    print("This calculator demonstrates Python basics in action!")
    
    while True:
        display_menu()
        
        choice = input("\n👉 Enter your choice (0-9): ").strip()
        
        # Exit option
        if choice == '0':
            print("\n👋 Thank you for using the calculator!")
            print(f"📊 Total calculations performed: {len(calculation_history)}")
            break
        
        # View history
        elif choice == '8':
            show_history()
            input("\nPress Enter to continue...")
            continue
        
        # Clear history
        elif choice == '9':
            clear_history()
            input("\nPress Enter to continue...")
            continue
        
        # Mathematical operations
        elif choice in ['1', '2', '3', '4', '5', '6', '7']:
            
            # Square root only needs one number
            if choice == '6':
                num = get_number("\n📝 Enter a number: ")
                result = square_root(num)
                operation = f"√{num}"
            
            else:
                # Get two numbers for other operations
                num1 = get_number("\n📝 Enter first number: ")
                num2 = get_number("📝 Enter second number: ")
                
                # Perform the selected operation
                if choice == '1':
                    result = add(num1, num2)
                    operation = f"{num1} + {num2}"
                elif choice == '2':
                    result = subtract(num1, num2)
                    operation = f"{num1} - {num2}"
                elif choice == '3':
                    result = multiply(num1, num2)
                    operation = f"{num1} × {num2}"
                elif choice == '4':
                    result = divide(num1, num2)
                    operation = f"{num1} ÷ {num2}"
                elif choice == '5':
                    result = power(num1, num2)
                    operation = f"{num1} ^ {num2}"
                elif choice == '7':
                    result = percentage(num1, num2)
                    operation = f"{num1}% of {num2}"
            
            # Display and save result
            print("\n" + "-" * 50)
            if isinstance(result, str):  # Error message
                print(f"❌ {result}")
            else:
                print(f"✅ {operation} = {result}")
                add_to_history(f"{operation} = {result}")
            print("-" * 50)
            
            input("\nPress Enter to continue...")
        
        else:
            print("\n❌ Invalid choice! Please select a number from 0-9.")
            input("\nPress Enter to continue...")

# ==========================================
# RUN THE CALCULATOR
# ==========================================

if __name__ == "__main__":
    calculator()

# ==========================================
# LEARNING NOTES
# ==========================================

"""
What you've learned from this project:

1. FUNCTIONS:
   - Defined multiple functions for different operations
   - Used parameters and return values
   - Created utility functions for code organization

2. CONTROL FLOW:
   - Used while loops for the main menu
   - Implemented if-elif-else for menu choices
   - Handled different cases with conditional logic

3. DATA STRUCTURES:
   - Used lists to store calculation history
   - Worked with strings for displaying information

4. ERROR HANDLING:
   - Used try-except for input validation
   - Handled division by zero
   - Validated user input

5. USER INTERACTION:
   - Created interactive menu system
   - Got input from users
   - Displayed formatted output

6. CODE ORGANIZATION:
   - Separated concerns into different functions
   - Used meaningful variable and function names
   - Added comments and documentation

NEXT STEPS:
- Try modifying the calculator to add new operations
- Add more scientific functions (sin, cos, tan)
- Save history to a file
- Create a GUI version using tkinter
"""
