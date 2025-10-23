"""
Project 2: Password Generator
=============================

A secure password generator that demonstrates:
- String manipulation
- Random number generation
- User input validation
- Security best practices
"""

import random
import string
import secrets  # More secure than random for passwords

class PasswordGenerator:
    def __init__(self):
        # Character sets for password generation
        self.lowercase = string.ascii_lowercase
        self.uppercase = string.ascii_uppercase
        self.digits = string.digits
        self.special_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        
        # Common weak passwords to avoid
        self.weak_patterns = [
            "password", "123456", "qwerty", "abc123", 
            "password123", "admin", "letmein", "welcome"
        ]
    
    def generate_password(self, length=12, include_uppercase=True, 
                         include_lowercase=True, include_digits=True, 
                         include_special=True, exclude_ambiguous=False):
        """Generate a secure password with specified criteria"""
        
        if length < 4:
            raise ValueError("Password length must be at least 4 characters")
        
        # Build character set based on requirements
        chars = ""
        required_chars = []
        
        if include_lowercase:
            chars += self.lowercase
            if not exclude_ambiguous:
                required_chars.append(secrets.choice(self.lowercase))
            else:
                # Exclude ambiguous characters: l, o
                safe_lowercase = self.lowercase.replace('l', '').replace('o', '')
                chars = chars.replace('l', '').replace('o', '')
                required_chars.append(secrets.choice(safe_lowercase))
        
        if include_uppercase:
            chars += self.uppercase
            if not exclude_ambiguous:
                required_chars.append(secrets.choice(self.uppercase))
            else:
                # Exclude ambiguous characters: I, O
                safe_uppercase = self.uppercase.replace('I', '').replace('O', '')
                chars = chars.replace('I', '').replace('O', '')
                required_chars.append(secrets.choice(safe_uppercase))
        
        if include_digits:
            chars += self.digits
            if not exclude_ambiguous:
                required_chars.append(secrets.choice(self.digits))
            else:
                # Exclude ambiguous characters: 0, 1
                safe_digits = self.digits.replace('0', '').replace('1', '')
                chars = chars.replace('0', '').replace('1', '')
                required_chars.append(secrets.choice(safe_digits))
        
        if include_special:
            chars += self.special_chars
            required_chars.append(secrets.choice(self.special_chars))
        
        if not chars:
            raise ValueError("At least one character type must be selected")
        
        # Generate password ensuring at least one character from each selected type
        password_chars = required_chars.copy()
        
        # Fill remaining length with random characters
        for _ in range(length - len(required_chars)):
            password_chars.append(secrets.choice(chars))
        
        # Shuffle the password to avoid predictable patterns
        secrets.SystemRandom().shuffle(password_chars)
        
        return ''.join(password_chars)
    
    def generate_multiple_passwords(self, count=5, **kwargs):
        """Generate multiple password options"""
        passwords = []
        for _ in range(count):
            password = self.generate_password(**kwargs)
            passwords.append(password)
        return passwords
    
    def check_password_strength(self, password):
        """Analyze password strength and provide feedback"""
        score = 0
        feedback = []
        
        # Length check
        if len(password) >= 12:
            score += 2
            feedback.append("✅ Good length (12+ characters)")
        elif len(password) >= 8:
            score += 1
            feedback.append("⚠️ Adequate length (8+ characters)")
        else:
            feedback.append("❌ Too short (less than 8 characters)")
        
        # Character variety checks
        has_lower = any(c.islower() for c in password)
        has_upper = any(c.isupper() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_special = any(c in self.special_chars for c in password)
        
        char_types = sum([has_lower, has_upper, has_digit, has_special])
        
        if char_types >= 4:
            score += 2
            feedback.append("✅ Uses all character types")
        elif char_types >= 3:
            score += 1
            feedback.append("⚠️ Uses 3 character types")
        else:
            feedback.append("❌ Limited character variety")
        
        # Check for weak patterns
        password_lower = password.lower()
        for weak in self.weak_patterns:
            if weak in password_lower:
                score -= 2
                feedback.append(f"❌ Contains weak pattern: '{weak}'")
                break
        
        # Check for repeated characters
        if len(set(password)) < len(password) * 0.7:
            score -= 1
            feedback.append("⚠️ Too many repeated characters")
        
        # Determine strength level
        if score >= 4:
            strength = "🟢 STRONG"
        elif score >= 2:
            strength = "🟡 MODERATE"
        else:
            strength = "🔴 WEAK"
        
        return {
            "strength": strength,
            "score": score,
            "feedback": feedback
        }
    
    def generate_passphrase(self, word_count=4, separator="-"):
        """Generate a memorable passphrase using random words"""
        # Simple word list for demonstration
        words = [
            "apple", "bridge", "castle", "dragon", "eagle", "forest",
            "guitar", "harbor", "island", "jungle", "knight", "lemon",
            "mountain", "ocean", "palace", "quiet", "river", "sunset",
            "tiger", "umbrella", "village", "wizard", "yellow", "zebra"
        ]
        
        selected_words = [secrets.choice(words) for _ in range(word_count)]
        
        # Capitalize first letter of each word and add a random number
        passphrase_words = [word.capitalize() for word in selected_words]
        passphrase_words.append(str(secrets.randbelow(100)))
        
        return separator.join(passphrase_words)

def demo_password_generator():
    """Demonstrate the password generator functionality"""
    print("🔐 PASSWORD GENERATOR DEMO")
    print("=" * 40)
    
    generator = PasswordGenerator()
    
    # Generate basic passwords
    print("\n1. Basic password generation:")
    print("-" * 30)
    for i in range(3):
        password = generator.generate_password()
        print(f"Password {i+1}: {password}")
    
    # Generate passwords with different requirements
    print("\n2. Custom password requirements:")
    print("-" * 35)
    
    configs = [
        {"length": 8, "include_special": False, "name": "Simple (no special chars)"},
        {"length": 16, "exclude_ambiguous": True, "name": "Long (no ambiguous chars)"},
        {"length": 10, "include_uppercase": False, "name": "No uppercase"},
    ]
    
    for config in configs:
        name = config.pop("name")
        password = generator.generate_password(**config)
        print(f"{name}: {password}")
    
    # Generate multiple options
    print("\n3. Multiple password options:")
    print("-" * 32)
    passwords = generator.generate_multiple_passwords(count=3, length=14)
    for i, password in enumerate(passwords, 1):
        print(f"Option {i}: {password}")
    
    # Password strength analysis
    print("\n4. Password strength analysis:")
    print("-" * 33)
    
    test_passwords = [
        "password123",  # Weak
        "MyP@ssw0rd!",  # Moderate
        "Tr0ub4dor&3",  # Strong
        generator.generate_password(length=16)  # Generated
    ]
    
    for password in test_passwords:
        print(f"\nPassword: {password}")
        analysis = generator.check_password_strength(password)
        print(f"Strength: {analysis['strength']} (Score: {analysis['score']})")
        for feedback in analysis['feedback']:
            print(f"  {feedback}")
    
    # Generate passphrases
    print("\n5. Memorable passphrases:")
    print("-" * 25)
    for i in range(3):
        passphrase = generator.generate_passphrase()
        print(f"Passphrase {i+1}: {passphrase}")
    
    # Different passphrase styles
    print("\n6. Different passphrase styles:")
    print("-" * 33)
    styles = [
        {"word_count": 3, "separator": "_", "name": "Short with underscores"},
        {"word_count": 5, "separator": ".", "name": "Long with dots"},
        {"word_count": 4, "separator": "", "name": "No separator"},
    ]
    
    for style in styles:
        name = style.pop("name")
        passphrase = generator.generate_passphrase(**style)
        print(f"{name}: {passphrase}")

def interactive_password_generator():
    """Interactive version for real use"""
    print("\n" + "="*50)
    print("🔐 INTERACTIVE PASSWORD GENERATOR")
    print("="*50)
    
    generator = PasswordGenerator()
    
    # Simulate interactive choices
    choices = ["1", "2", "3", "4", "5"]
    
    for choice in choices:
        print(f"\n📋 MENU:")
        print("1. Generate basic password")
        print("2. Generate custom password")
        print("3. Generate multiple passwords")
        print("4. Check password strength")
        print("5. Generate passphrase")
        print("6. Quit")
        
        print(f"\nChoice: {choice}")
        
        if choice == "1":
            password = generator.generate_password()
            print(f"Generated password: {password}")
            
            # Show strength analysis
            analysis = generator.check_password_strength(password)
            print(f"Strength: {analysis['strength']}")
        
        elif choice == "2":
            # Simulate custom settings
            print("Custom settings:")
            length = 14
            include_special = True
            exclude_ambiguous = True
            print(f"Length: {length}")
            print(f"Include special chars: {include_special}")
            print(f"Exclude ambiguous: {exclude_ambiguous}")
            
            password = generator.generate_password(
                length=length,
                include_special=include_special,
                exclude_ambiguous=exclude_ambiguous
            )
            print(f"Generated password: {password}")
        
        elif choice == "3":
            passwords = generator.generate_multiple_passwords(count=3)
            print("Password options:")
            for i, password in enumerate(passwords, 1):
                print(f"  {i}. {password}")
        
        elif choice == "4":
            test_password = "TestPassword123!"
            print(f"Checking password: {test_password}")
            analysis = generator.check_password_strength(test_password)
            print(f"Strength: {analysis['strength']}")
            for feedback in analysis['feedback']:
                print(f"  {feedback}")
        
        elif choice == "5":
            passphrase = generator.generate_passphrase()
            print(f"Generated passphrase: {passphrase}")
        
        elif choice == "6":
            print("👋 Thanks for using the Password Generator!")
            break

if __name__ == "__main__":
    # Run the demo
    demo_password_generator()
    
    # Run interactive version
    interactive_password_generator()
    
    print("\n" + "="*60)
    print("💡 This project demonstrates:")
    print("- Random number generation and security")
    print("- String manipulation and validation")
    print("- Object-oriented programming")
    print("- Security best practices")
    print("\n🔒 Remember: Use unique, strong passwords for every account!")