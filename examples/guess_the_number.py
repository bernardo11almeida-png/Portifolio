"""
Guess the Number Game
====================

A fun game that demonstrates:
- Random number generation
- Loops and conditionals
- User input validation
- Game logic
"""

import random

def guess_the_number():
    """Main game function"""
    print("🎯 GUESS THE NUMBER GAME")
    print("=" * 25)
    print("I'm thinking of a number between 1 and 100!")
    print("Can you guess it?")
    
    # Generate random number
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 7
    
    # For demonstration, let's simulate some guesses
    # In a real game, you'd use input() from the user
    simulated_guesses = [50, 75, 62, 68, 65, 67, secret_number]
    
    print(f"(Secret number is {secret_number} - but don't tell anyone! 🤫)")
    print(f"You have {max_attempts} attempts.")
    print()
    
    for guess in simulated_guesses:
        if attempts >= max_attempts:
            break
            
        attempts += 1
        print(f"Attempt {attempts}/{max_attempts}")
        print(f"Your guess: {guess}")
        
        if guess == secret_number:
            print("🎉 CONGRATULATIONS! You guessed it!")
            print(f"You found the number in {attempts} attempts!")
            
            # Give feedback based on performance
            if attempts <= 3:
                print("🌟 Amazing! You're a guessing master!")
            elif attempts <= 5:
                print("👍 Great job! Nice guessing skills!")
            else:
                print("👌 Good work! You got it!")
            return
        
        elif guess < secret_number:
            print("📈 Too low! Try a higher number.")
        else:
            print("📉 Too high! Try a lower number.")
        
        remaining = max_attempts - attempts
        if remaining > 0:
            print(f"You have {remaining} attempts left.")
        print("-" * 30)
    
    # If we get here, player ran out of attempts
    if attempts >= max_attempts:
        print("💥 Game Over!")
        print(f"The number was {secret_number}.")
        print("Better luck next time!")

def play_again_demo():
    """Demonstrate a play-again loop"""
    print("\n" + "="*40)
    print("🔄 PLAY AGAIN FEATURE DEMO")
    print("="*40)
    
    games_played = 0
    # Simulate playing multiple games
    play_responses = ["yes", "y", "no"]
    
    for response in play_responses:
        games_played += 1
        print(f"\nGame {games_played} completed!")
        print(f"Play again? (yes/no): {response}")
        
        if response.lower() in ['yes', 'y']:
            print("🎮 Starting new game...")
            print("(Game would start here)")
        else:
            print("👋 Thanks for playing!")
            break
    
    print(f"Total games played: {games_played}")

def difficulty_levels():
    """Demonstrate different difficulty levels"""
    print("\n" + "="*40)
    print("🎚️ DIFFICULTY LEVELS")
    print("="*40)
    
    difficulties = {
        "easy": {"range": (1, 50), "attempts": 10},
        "medium": {"range": (1, 100), "attempts": 7},
        "hard": {"range": (1, 200), "attempts": 5}
    }
    
    for level, settings in difficulties.items():
        min_num, max_num = settings["range"]
        attempts = settings["attempts"]
        
        print(f"\n{level.upper()} Mode:")
        print(f"  Range: {min_num} - {max_num}")
        print(f"  Attempts: {attempts}")
        print(f"  Example number: {random.randint(min_num, max_num)}")

if __name__ == "__main__":
    # Run the main game
    guess_the_number()
    
    # Show additional features
    play_again_demo()
    difficulty_levels()
    
    print("\n🎉 Thanks for checking out the Guess the Number game!")
    print("This example shows loops, conditionals, and game logic!")