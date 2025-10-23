#!/usr/bin/env python3
"""
Project 4: Text File Analyzer
Analyze text files and provide statistics
"""

import os
import re
from collections import Counter

class TextAnalyzer:
    def __init__(self, filename):
        self.filename = filename
        self.text = ""
        self.words = []
        self.sentences = []
    
    def load_file(self):
        """Load text from file"""
        try:
            with open(self.filename, 'r', encoding='utf-8') as file:
                self.text = file.read()
            return True
        except FileNotFoundError:
            print(f"Error: File '{self.filename}' not found!")
            return False
        except Exception as e:
            print(f"Error reading file: {e}")
            return False
    
    def analyze(self):
        """Perform text analysis"""
        if not self.text:
            print("No text to analyze!")
            return
        
        # Basic statistics
        char_count = len(self.text)
        char_count_no_spaces = len(self.text.replace(' ', ''))
        
        # Word analysis
        self.words = re.findall(r'\b\w+\b', self.text.lower())
        word_count = len(self.words)
        unique_words = len(set(self.words))
        
        # Sentence analysis
        self.sentences = re.split(r'[.!?]+', self.text)
        self.sentences = [s.strip() for s in self.sentences if s.strip()]
        sentence_count = len(self.sentences)
        
        # Paragraph analysis
        paragraphs = [p.strip() for p in self.text.split('\n\n') if p.strip()]
        paragraph_count = len(paragraphs)
        
        # Average calculations
        avg_words_per_sentence = word_count / sentence_count if sentence_count > 0 else 0
        avg_chars_per_word = char_count / word_count if word_count > 0 else 0
        
        # Display results
        print(f"\n=== Text Analysis for '{self.filename}' ===")
        print(f"File size: {os.path.getsize(self.filename)} bytes")
        print(f"Character count (with spaces): {char_count:,}")
        print(f"Character count (no spaces): {char_count_no_spaces:,}")
        print(f"Word count: {word_count:,}")
        print(f"Unique words: {unique_words:,}")
        print(f"Sentence count: {sentence_count:,}")
        print(f"Paragraph count: {paragraph_count:,}")
        print(f"Average words per sentence: {avg_words_per_sentence:.1f}")
        print(f"Average characters per word: {avg_chars_per_word:.1f}")
    
    def find_most_common_words(self, n=10):
        """Find the most common words"""
        if not self.words:
            print("No words to analyze!")
            return
        
        # Common words to exclude
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 'been', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should', 'may', 'might', 'must', 'can', 'this', 'that', 'these', 'those', 'i', 'you', 'he', 'she', 'it', 'we', 'they', 'me', 'him', 'her', 'us', 'them'}
        
        # Filter out stop words and short words
        filtered_words = [word for word in self.words if word not in stop_words and len(word) > 2]
        
        if not filtered_words:
            print("No significant words found after filtering!")
            return
        
        word_counts = Counter(filtered_words)
        most_common = word_counts.most_common(n)
        
        print(f"\n=== Top {n} Most Common Words ===")
        for i, (word, count) in enumerate(most_common, 1):
            print(f"{i:2d}. {word:<15} ({count} times)")
    
    def find_longest_words(self, n=10):
        """Find the longest words"""
        if not self.words:
            print("No words to analyze!")
            return
        
        # Get unique words and sort by length
        unique_words = list(set(self.words))
        unique_words.sort(key=len, reverse=True)
        
        print(f"\n=== Top {n} Longest Words ===")
        for i, word in enumerate(unique_words[:n], 1):
            print(f"{i:2d}. {word:<20} ({len(word)} characters)")
    
    def find_sentiment_words(self):
        """Find positive and negative words (simple sentiment analysis)"""
        if not self.words:
            print("No words to analyze!")
            return
        
        # Simple positive and negative word lists
        positive_words = {'good', 'great', 'excellent', 'amazing', 'wonderful', 'fantastic', 'awesome', 'brilliant', 'outstanding', 'perfect', 'beautiful', 'love', 'like', 'enjoy', 'happy', 'pleased', 'satisfied', 'success', 'win', 'victory', 'triumph', 'best', 'better', 'improve', 'progress', 'achieve', 'accomplish'}
        negative_words = {'bad', 'terrible', 'awful', 'horrible', 'disgusting', 'hate', 'dislike', 'angry', 'sad', 'disappointed', 'frustrated', 'fail', 'failure', 'lose', 'defeat', 'worst', 'worse', 'problem', 'issue', 'trouble', 'difficult', 'hard', 'impossible', 'wrong', 'error', 'mistake', 'stupid', 'dumb', 'ugly'}
        
        positive_found = [word for word in self.words if word in positive_words]
        negative_found = [word for word in self.words if word in negative_words]
        
        print(f"\n=== Sentiment Analysis ===")
        print(f"Positive words found: {len(positive_found)}")
        if positive_found:
            print(f"  Examples: {', '.join(set(positive_found))}")
        
        print(f"Negative words found: {len(negative_found)}")
        if negative_found:
            print(f"  Examples: {', '.join(set(negative_found))}")
        
        # Simple sentiment score
        sentiment_score = len(positive_found) - len(negative_found)
        if sentiment_score > 0:
            print(f"Overall sentiment: Positive (+{sentiment_score})")
        elif sentiment_score < 0:
            print(f"Overall sentiment: Negative ({sentiment_score})")
        else:
            print("Overall sentiment: Neutral (0)")

def create_sample_file():
    """Create a sample text file for analysis"""
    sample_text = """Python is a wonderful programming language that is both powerful and easy to learn. 
It has a simple syntax that makes it perfect for beginners, yet it's powerful enough for professional developers.

The Python community is amazing and supportive. There are countless libraries and frameworks available, 
making Python suitable for web development, data science, machine learning, and automation.

Many companies use Python for their backend systems, data analysis, and artificial intelligence projects. 
The language continues to grow in popularity because of its versatility and readability.

Learning Python opens up many career opportunities. Whether you want to become a web developer, 
data scientist, or AI engineer, Python skills are highly valued in the job market.

The best part about Python is that it's free and open-source. You can start learning today 
without any cost, and there are plenty of free resources available online."""
    
    with open("sample_text.txt", "w", encoding="utf-8") as file:
        file.write(sample_text)
    
    print("Sample text file 'sample_text.txt' created!")

def main():
    """Main application function"""
    print("=== Text File Analyzer ===")
    print("This tool analyzes text files and provides detailed statistics.")
    
    while True:
        print("\nOptions:")
        print("1. Analyze a text file")
        print("2. Create sample text file")
        print("3. Exit")
        
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == "1":
            filename = input("Enter the filename to analyze: ").strip()
            if not filename:
                print("Please enter a filename!")
                continue
            
            analyzer = TextAnalyzer(filename)
            if analyzer.load_file():
                analyzer.analyze()
                analyzer.find_most_common_words()
                analyzer.find_longest_words()
                analyzer.find_sentiment_words()
        
        elif choice == "2":
            create_sample_file()
        
        elif choice == "3":
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()