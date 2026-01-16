
from counter.word_count import count_words
from counter.char_count import count_characters
from counter.vowel_count import count_vowels
from utils.input_handler import get_text

def main():
    while True:
        print("\n--- WORD COUNTER TOOL ---")
        print("1. Count Words")
        print("2. Count Characters")
        print("3. Count Vowels")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            text = get_text()
            print("Total Words:", count_words(text))
        elif choice == "2":
            text = get_text()
            print("Total Characters:", count_characters(text))
        elif choice == "3":
            text = get_text()
            print("Total Vowels:", count_vowels(text))
        elif choice == "4":
            print("Exiting Word Counter Tool...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
