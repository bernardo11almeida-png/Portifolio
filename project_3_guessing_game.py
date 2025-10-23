#!/usr/bin/env python3
"""
Project 3: Number Guessing Game
A fun guessing game where the computer generates a random number
"""

import random
import time

def guessing_game():
    """Main guessing game function"""
    print("=== Number Guessing Game ===")
    print("I'm thinking of a number between 1 and 100.")
    print("Can you guess what it is?")
    
    # Generate random number
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 10
    
    print(f"You have {max_attempts} attempts to guess the number!")
    print("-" * 40)
    
    while attempts < max_attempts:
        try:
            # Get user's guess
            guess = int(input(f"Attempt {attempts + 1}: Enter your guess (1-100): "))
            attempts += 1
            
            # Check the guess
            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100!")
                attempts -= 1  # Don't count invalid attempts
                continue
            
            if guess == secret_number:
                print(f"🎉 Congratulations! You guessed it in {attempts} attempts!")
                print(f"The secret number was {secret_number}")
                break
            elif guess < secret_number:
                print("Too low! Try a higher number.")
            else:
                print("Too high! Try a lower number.")
            
            # Show remaining attempts
            remaining = max_attempts - attempts
            if remaining > 0:
                print(f"You have {remaining} attempts left.")
            print()
            
        except ValueError:
            print("Please enter a valid number!")
            attempts -= 1  # Don't count invalid attempts
        except KeyboardInterrupt:
            print("\nGame interrupted. Goodbye!")
            return
    
    # Game over
    if attempts >= max_attempts:
        print(f"😞 Game over! You've used all {max_attempts} attempts.")
        print(f"The secret number was {secret_number}")
    
    # Ask if player wants to play again
    play_again = input("\nWould you like to play again? (y/n): ").lower()
    if play_again == 'y':
        print("\n" + "="*50)
        guessing_game()

def advanced_guessing_game():
    """Advanced version with difficulty levels"""
    print("=== Advanced Number Guessing Game ===")
    print("Choose difficulty level:")
    print("1. Easy (1-50, 10 attempts)")
    print("2. Medium (1-100, 7 attempts)")
    print("3. Hard (1-200, 5 attempts)")
    print("4. Expert (1-500, 3 attempts)")
    
    while True:
        try:
            choice = int(input("Enter difficulty (1-4): "))
            
            if choice == 1:
                max_num, max_attempts = 50, 10
                break
            elif choice == 2:
                max_num, max_attempts = 100, 7
                break
            elif choice == 3:
                max_num, max_attempts = 200, 5
                break
            elif choice == 4:
                max_num, max_attempts = 500, 3
                break
            else:
                print("Please enter 1, 2, 3, or 4!")
        except ValueError:
            print("Please enter a valid number!")
    
    secret_number = random.randint(1, max_num)
    attempts = 0
    
    print(f"I'm thinking of a number between 1 and {max_num}.")
    print(f"You have {max_attempts} attempts to guess it!")
    print("-" * 50)
    
    while attempts < max_attempts:
        try:
            guess = int(input(f"Attempt {attempts + 1}: Enter your guess (1-{max_num}): "))
            attempts += 1
            
            if guess < 1 or guess > max_num:
                print(f"Please enter a number between 1 and {max_num}!")
                attempts -= 1
                continue
            
            if guess == secret_number:
                print(f"🎉 Amazing! You guessed it in {attempts} attempts!")
                print(f"The secret number was {secret_number}")
                return
            elif guess < secret_number:
                print("Too low!")
            else:
                print("Too high!")
            
            remaining = max_attempts - attempts
            if remaining > 0:
                print(f"Attempts left: {remaining}")
            print()
            
        except ValueError:
            print("Please enter a valid number!")
            attempts -= 1
        except KeyboardInterrupt:
            print("\nGame interrupted. Goodbye!")
            return
    
    print(f"😞 Game over! The secret number was {secret_number}")

def main():
    """Main menu"""
    print("Welcome to the Number Guessing Game!")
    print("Choose game mode:")
    print("1. Classic Game")
    print("2. Advanced Game (with difficulty levels)")
    print("3. Exit")
    
    while True:
        try:
            choice = int(input("Enter your choice (1-3): "))
            
            if choice == 1:
                guessing_game()
                break
            elif choice == 2:
                advanced_guessing_game()
                break
            elif choice == 3:
                print("Thanks for playing! Goodbye!")
                break
            else:
                print("Please enter 1, 2, or 3!")
        except ValueError:
            print("Please enter a valid number!")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break

if __name__ == "__main__":
    main()