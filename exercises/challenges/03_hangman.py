# Challenge: Hangman
# Difficulty: 🔴 Boss Level
#
# Your mission:
# Create the classic word-guessing game Hangman!
#
# Requirements:
# 1. Pick a random word from a list of words
# 2. Show blanks for unguessed letters (like "_ _ _ _ _")
# 3. Let the player guess one letter at a time
# 4. Show correctly guessed letters in their positions
# 5. Track wrong guesses (max 6 wrong guesses before losing)
# 6. Win if they guess all letters before running out of guesses
#
# BONUS ideas:
# - Draw ASCII art of the hangman that builds with each wrong guess
# - Add categories (animals, foods, games)
# - Show the wrong letters they've already guessed
#
# Hints:
# - Keep a list of guessed letters
# - Use a loop to check each letter in the word
# - Use "letter in word" to check if a letter is in the word
#
# Example interaction:
#   === HANGMAN ===
#   
#   Word: _ _ _ _ _
#   Wrong guesses: 0/6
#   Guessed letters: 
#   
#   Guess a letter: e
#   Good guess!
#   
#   Word: _ _ _ _ e
#   Wrong guesses: 0/6
#   Guessed letters: e
#   
#   Guess a letter: a
#   Wrong!
#   
#   Word: _ _ _ _ e
#   Wrong guesses: 1/6
#   Guessed letters: e, a
#   ...

import random

# A list of words to choose from
words = ["python", "coding", "computer", "keyboard", "mouse", "screen", "gaming"]

# Write your code below:

