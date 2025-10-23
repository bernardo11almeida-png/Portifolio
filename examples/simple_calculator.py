"""
Simple Calculator Example
=========================

A basic calculator that demonstrates Python fundamentals:
- Variables and user input
- Functions
- Control flow
- Error handling
"""

def add(x, y):
    """Add two numbers"""
    return x + y

def subtract(x, y):
    """Subtract two numbers"""
    return x - y

def multiply(x, y):
    """Multiply two numbers"""
    return x * y

def divide(x, y):
    """Divide two numbers"""
    if y == 0:
        return "Error: Cannot divide by zero!"
    return x / y

def calculator():
    """Main calculator function"""
    print("🧮 Simple Calculator")
    print("=" * 20)
    print("Operations:")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    print("5. Quit")
    
    while True:
        # In a real program, you'd use input() here
        # For demonstration, let's simulate some operations
        operations = [
            ("1", 10, 5),  # Add 10 + 5
            ("2", 10, 3),  # Subtract 10 - 3
            ("3", 4, 7),   # Multiply 4 * 7
            ("4", 15, 3),  # Divide 15 / 3
            ("4", 10, 0),  # Divide by zero (error case)
            ("5", 0, 0)    # Quit
        ]
        
        for choice, num1, num2 in operations:
            print(f"\nChoice: {choice}")
            
            if choice == '5':
                print("👋 Thanks for using the calculator!")
                return
            
            if choice in ['1', '2', '3', '4']:
                print(f"First number: {num1}")
                print(f"Second number: {num2}")
                
                if choice == '1':
                    result = add(num1, num2)
                    print(f"Result: {num1} + {num2} = {result}")
                
                elif choice == '2':
                    result = subtract(num1, num2)
                    print(f"Result: {num1} - {num2} = {result}")
                
                elif choice == '3':
                    result = multiply(num1, num2)
                    print(f"Result: {num1} * {num2} = {result}")
                
                elif choice == '4':
                    result = divide(num1, num2)
                    if isinstance(result, str):  # Error message
                        print(f"Result: {result}")
                    else:
                        print(f"Result: {num1} / {num2} = {result}")
            else:
                print("❌ Invalid choice! Please try again.")

if __name__ == "__main__":
    calculator()