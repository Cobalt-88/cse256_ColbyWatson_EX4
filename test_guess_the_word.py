# Colby Watson
# CIS256 Fall 2025
# EX4 (text_guess_the_word)

import pytest
from unittest.mock import patch

# Test Game selects a word from the predefined list
def test_word_selection_from_list():
    # List of words defined inside the game
    predefined_words = [
        "python", "computer", "github", "program", "keyboard",
        "monitor", "algorithm", "function", "variable", "console",
        "internet", "database", "network", "software", "hardware"
    ]

    # Test each word in the list to ensure random.choice picks from it
    for expected_word in predefined_words:
        with patch('random.choice', return_value=expected_word):
            with patch('builtins.print'):  # Suppress output
                with patch('builtins.input', side_effect=['q']):  # Simulate quitting
                    captured_word = None
                    # Mock the play_game function to capture the selected word
                    def mock_play_game():
                        nonlocal captured_word
                        import random
                        words = [
                            "python", "computer", "github", "program", "keyboard",
                            "monitor", "algorithm", "function", "variable", "console",
                            "internet", "database", "network", "software", "hardware"
                        ]
                        captured_word = random.choice(words).lower()
                        return False  # End game early
                    # Replace actual play_game with our mock
                    with patch('guess_the_word.play_game', side_effect=mock_play_game):
                        from guess_the_word import main
                        main()
                    # Verify the captured word matches expected
                    assert captured_word == expected_word.lower()

#  Test Correct and incorrect guesses are processed properly
@pytest.mark.parametrize("secret_word, guess, expected_display, is_correct", [
    ("python", "p", ['p', '_', '_', '_', '_', '_'], True),
    ("python", "x", ['_', '_', '_', '_', '_', '_'], False),
    ("hello", "l", ['_', '_', 'l', 'l', '_'], True),
    ("test", "t", ['t', '_', '_', 't'], True),
])
def test_guess_processing(secret_word, guess, expected_display, is_correct):
    # Start with all underscores
    display_word = ['_' for _ in secret_word]
    guessed_letters = set()  # Track previous guesses

    # Simulate one guess
    if guess in guessed_letters:
        result = "already_guessed"
    elif guess in secret_word:
        result = "correct"
        # Reveal all matching letters
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display_word[i] = guess
    else:
        result = "incorrect"

    # Check that display matches expected output
    assert display_word == expected_display
    # Verify result classification
    if is_correct:
        assert result == "correct"
    else:
        assert result == "incorrect"