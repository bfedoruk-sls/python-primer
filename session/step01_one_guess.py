# ============================================================
# Ontario Tech University | Student Learning Support (SLS)
# Teaching and Learning Centre · Coding and Programming
# ------------------------------------------------------------
# File:        step01_one_guess.py
# Topic:       Building Wordle in Python (C&P Primers)
# Description: Step 1 of 8. A secret word and one guess:
#              input(), cleaning text with .strip() and
#              .upper(), and comparing with ==.
# Author:      Benjamin D. Fedoruk
# Contact:     Benjamin.Fedoruk@ontariotechu.ca
# Created:     2026-12-09
# License:     SPDX-License-Identifier: MIT  (see LICENSE)
#
# This is a learning resource, not an assignment solution.
# Do not submit it, or adapt it and submit it, as your own work.
# ============================================================
"""
C&P Primers: Python Capstone, Building Wordle
STEP 1 of 8: One secret word, one guess

Wordle in one sentence: there is a secret five-letter word, you get six
guesses, and after each guess the game tells you which letters are right.

We start much smaller than that. In this step the game has a secret word,
asks for ONE guess, and says whether you got it. That's it. Every later
step will be this program plus one new idea.

New ideas in this step:
  - variables and strings
  - constants (a name written in CAPITALS that we promise not to change)
  - input() to read what the player types
  - cleaning up input with .strip() and .upper()
  - comparing strings with ==
  - if / else
  - f-strings for building messages

Run it:
  python step01_one_guess.py
"""

# The secret word. Writing the name in capitals is a Python convention
# that means "this is a constant: set it once and never change it".
# Python won't stop you from changing it, but other programmers will
# read the capitals as a promise.
#
# For the first seven steps the secret word is always PRINT. A fixed
# word makes the game easy to test: we always know the right answer.
# In step 8 the game will pick a random word instead.
SECRET = "PRINT"

print("Welcome to Wordle!")
print("I'm thinking of a 5-letter word.")

# input() shows a prompt, waits for the player to press Enter, and gives
# back whatever they typed, as a string.
#
# Players type things in all sorts of ways: "print", "Print", " PRINT ".
# We tidy the text up straight away so the rest of the program only ever
# sees one clean form:
#   .strip()  removes spaces (and tabs, newlines) from both ends
#   .upper()  turns every letter into a capital
# Calling one method straight after another like this is called
# "chaining". It runs left to right: first strip, then upper.
guess = input("Your guess: ").strip().upper()

# == compares two strings letter by letter, and is True only if they
# match exactly. Because we upper-cased the guess, "print" will match.
if guess == SECRET:
    print("You got it!")
else:
    # An f-string (note the f before the quotes) lets us drop the value
    # of a variable straight into the text by writing it in { }.
    print(f"Not quite. You guessed {guess}, but the word was {SECRET}.")

# One guess and the answer handed to you isn't much of a game yet.
# Next step: instead of just "right" or "wrong", we'll look at the guess
# one letter at a time.
