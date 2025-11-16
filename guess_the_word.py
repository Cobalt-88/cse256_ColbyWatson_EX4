# Colby Watson
# CIS256 Fall 2025
# EX4  (guess_the_word)

import random

def play_game():
    # Predefined list of words
    words = [
        "python", "computer", "github", "program", "keyboard",
        "monitor", "algorithm", "function", "variable", "console",
        "internet", "database", "network", "software", "hardware"
    ]

    # Select random word
    secret_word = random.choice(words).lower()
    word_length = len(secret_word)
    attempts = 6  # Max attempts

    # Display state underscores for unguessed letters
    display_word = ['_' for _ in secret_word]

    # Track guessed letters to prevent duplicates
    guessed_letters = set()

    print("\nWelcome to Guess the Word!")
    print(f"Word length: {word_length} letters")
    print(f"You have {attempts} attempts remaining.\n")

    # Game loop
    while attempts > 0:
        # Show current state
        print("Current word: ", ' '.join(display_word))
        print(f"Attempts left: {attempts}")

        # Check if word is fully guessed
        if '_' not in display_word:
            return True

        # Get user guess
        while True:
            guess = input("\nGuess a letter: ").lower().strip()
            if len(guess) == 1 and guess.isalpha():
                break
            print("Please enter a single letter!")

        # Check guess
        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            # Reveal all occurrences
            print("Good guess!")
            for i in range(word_length):
                if secret_word[i] == guess:
                    display_word[i] = guess
        else:
            # Wrong guess
            print("Wrong guess!")
            attempts -= 1

    #  Game over  out of attempts
    print(f"\nGame Over!")
    print(f"The word was: **{secret_word.upper()}**")
    return False


def main():
    print("=== CSE256 Word Guessing Game ===")

    while True:
        # Play game
        won = play_game()

        # Congratulatory message
        if won:
            print("\nCongratulations! You guessed the word correctly!")
        else:
            print("\nBetter luck next time!")

        # Play again?
        play_again = input("\nPlay again? (y/n): ").lower().strip()
        if play_again != 'y':
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()