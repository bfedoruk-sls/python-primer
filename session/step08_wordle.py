# ============================================================
# Ontario Tech University | Student Learning Support (SLS)
# Teaching and Learning Centre · Coding and Programming
# ------------------------------------------------------------
# File:        step08_wordle.py
# Topic:       Building Wordle in Python (C&P Primers)
# Description: Step 8 of 8. The finished game: random words
#              from text files, play again, and a running
#              score.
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
STEP 8 of 8: The finished game

Step 7 is a complete game of Wordle, but it isn't one you'd play twice:
the word is always PRINT, and it only knows about a hundred words. This
step adds the polish that makes it a real game:

  - a random secret word every game
  - word lists read from text files (answers.txt and allowed.txt), so
    you can add words without touching the code
  - "play again?" and a running score across games
  - the whole game tucked into functions, with a main() to run it

New ideas in this step:
  - reading a text file with open() and a with block
  - finding files next to the script with pathlib.Path(__file__)
  - try / except, to deal with a missing file politely
  - random.choice()
  - set union with | to combine two collections of words
  - functions that return a result (None meaning "didn't win")
  - if __name__ == "__main__": the standard way to start a program

Run it (answers.txt and allowed.txt must be in the same folder):
  python step08_wordle.py

If you see strange text like [30;42m instead of colours, your editor's
output window doesn't understand ANSI codes (IDLE is one of these). Run
the file from a terminal, or set USE_COLOUR = False below.
"""

import os
import random
import sys
from pathlib import Path

# On older Windows consoles, colour codes are switched off until a program
# runs a system command. Running an empty command is a well-known trick
# to switch them on. On macOS and Linux it does nothing harmful.
os.system("")

USE_COLOUR = True

# Each ANSI code starts with ESC (written "\033" in Python), then "[",
# then numbers separated by semicolons, then "m". The numbers we use:
#   30 = black text      97 = bright white text
#   42 = green background
#   43 = yellow background
#   100 = grey background
#   0  = reset: go back to normal
TILE_COLOURS = {
    "correct": "\033[30;42m",   # black on green
    "present": "\033[30;43m",   # black on yellow
    "absent":  "\033[97;100m",  # white on grey
}
RESET = "\033[0m"

MAX_GUESSES = 6
WORD_LENGTH = 5

# ---- NEW IN STEP 8 -----------------------------------------------------------
# The word lists live in two plain text files, one word per line:
#   answers.txt  common words the game may pick as the secret word
#   allowed.txt  extra words the player may GUESS, but which will never
#                be the answer (so the answers stay fair and familiar)
ANSWERS_FILE = "answers.txt"
ALLOWED_FILE = "allowed.txt"


# Read one word list from a text file and return it as a list of words.
def load_words(filename):
    # Path(__file__) is the location of this .py file. .parent is the
    # folder it's in, and "/ filename" adds a file name onto that folder.
    # Building the path this way means the program finds its word lists
    # no matter which folder you run it from.
    path = Path(__file__).parent / filename

    try:
        # "with open(...) as f" opens the file and guarantees it is
        # closed again when the block ends, even if something goes wrong.
        with open(path, encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        # Without this, a missing file would crash with a long error.
        # Instead we explain what's wrong and stop the program cleanly.
        print(f"I couldn't find {filename}. It needs to be in the same")
        print(f"folder as this program: {Path(__file__).parent}")
        sys.exit(1)

    words = []
    for line in lines:
        word = line.strip().upper()
        # Skip blank lines and comment lines starting with #, and ignore
        # anything that isn't a proper five-letter word.
        if word == "" or word.startswith("#"):
            continue
        if len(word) == WORD_LENGTH and word.isalpha():
            words.append(word)
    return words
# ------------------------------------------------------------------------------


# CHANGED IN STEP 8: the allowed words are now passed in as a parameter,
# because they come from a file when the game starts instead of being
# written into the program.
def get_guess(turn, allowed_words):
    while True:
        guess = input(f"Guess {turn} of {MAX_GUESSES}: ").strip().upper()

        if len(guess) != WORD_LENGTH:
            print(f"  Please type exactly {WORD_LENGTH} letters.")
            continue
        if not guess.isalpha():
            print("  Letters only, please.")
            continue
        if guess not in allowed_words:
            print(f"  {guess} isn't in my word list. Try another word.")
            continue

        return guess


def check_guess(guess, secret):
    results = ["absent"] * len(guess)
    unused = {}

    for i in range(len(guess)):
        if guess[i] == secret[i]:
            results[i] = "correct"
        else:
            letter = secret[i]
            unused[letter] = unused.get(letter, 0) + 1

    for i in range(len(guess)):
        if results[i] == "correct":
            continue
        letter = guess[i]
        if unused.get(letter, 0) > 0:
            results[i] = "present"
            unused[letter] -= 1

    return results


# One tile: the letter with a space either side, painted in its colour.
# Without colour, we fall back to step 2's brackets.
def show_tile(letter, result):
    if USE_COLOUR:
        return f"{TILE_COLOURS[result]} {letter} {RESET}"
    if result == "correct":
        return f"[{letter}]"
    if result == "present":
        return f"({letter})"
    return f" {letter.lower()} "


def show_row(guess, results):
    pieces = []
    for letter, result in zip(guess, results):
        pieces.append(show_tile(letter, result))
    return " ".join(pieces)


def show_board(history):
    print()
    for guess, results in history:
        print("   " + show_row(guess, results))
    print()


# The three rows of a QWERTY keyboard.
KEYBOARD_ROWS = ["QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"]

# How good each result is. A higher number is better news for the player.
RANK = {"absent": 1, "present": 2, "correct": 3}


# Update what we know about each letter after a guess.
#
# letter_status is a dictionary like {"S": "absent", "T": "present"}.
# This function CHANGES that dictionary rather than returning a new one.
# Dictionaries (and lists) are passed to functions by reference: the
# function gets the same dictionary the caller has, not a copy, so the
# changes are still there after the function finishes.
def update_keyboard(letter_status, guess, results):
    for letter, result in zip(guess, results):
        if letter not in letter_status:
            # First time we've learned anything about this letter.
            letter_status[letter] = result
        elif RANK[result] > RANK[letter_status[letter]]:
            # Better news than before: upgrade it (never downgrade).
            letter_status[letter] = result


# Draw the keyboard. Letters we know nothing about are shown plain.
def show_keyboard(letter_status):
    # Each row is indented a little more than the one above, like a
    # real keyboard. enumerate() gives us the row number as well as the
    # row: 0 for the first row, 1 for the second, and so on.
    for row_number, row in enumerate(KEYBOARD_ROWS):
        print("   " + "  " * row_number, end="")
        for letter in row:
            if letter in letter_status:
                print(show_tile(letter, letter_status[letter]), end=" ")
            else:
                print(f" {letter} ", end=" ")
        print()  # end the row with a new line
    print()


# ---- CHANGED IN STEP 8 -------------------------------------------------------
# Everything that used to run at the bottom of the file now lives in
# functions. play_game() plays ONE game and reports how it went.
#
# It returns the number of guesses the player needed, or None if they
# didn't get the word. None is Python's way of saying "no value".
def play_game(answers, allowed_words):
    secret = random.choice(answers)  # pick one word at random

    history = []
    letter_status = {}

    for turn in range(1, MAX_GUESSES + 1):
        guess = get_guess(turn, allowed_words)

        results = check_guess(guess, secret)
        history.append((guess, results))
        show_board(history)
        update_keyboard(letter_status, guess, results)
        show_keyboard(letter_status)

        if guess == secret:
            print(f"You got it in {turn}!")
            return turn

    print(f"Out of guesses. The word was {secret}.")
    return None


# Ask a yes/no question until the player answers y or n.
def ask_yes_no(question):
    while True:
        answer = input(question).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("  Please type y or n.")


# Show how the player has done across all the games this session.
# wins_by_guesses is a list where position 1 holds how many games were
# won in 1 guess, position 2 how many in 2 guesses, and so on.
def show_stats(games_played, wins_by_guesses):
    wins = sum(wins_by_guesses)
    print(f"\nPlayed {games_played}, won {wins}.")
    for guesses in range(1, MAX_GUESSES + 1):
        count = wins_by_guesses[guesses]
        bar = "#" * count  # one # per game, e.g. "###" for 3
        print(f"  {guesses}: {count} {bar}")
    print()


def main():
    answers = load_words(ANSWERS_FILE)
    # A player may guess any answer word too, so we combine the two
    # lists. Turning each into a set and joining them with | (set union)
    # gives every word that is in either list, with no duplicates.
    allowed_words = set(load_words(ALLOWED_FILE)) | set(answers)

    print("Welcome to Wordle!")
    print(f"Guess the 5-letter word in {MAX_GUESSES} tries.")
    print("  ", end="")
    print(show_tile("A", "correct"), "right spot   ", end="")
    print(show_tile("B", "present"), "wrong spot   ", end="")
    print(show_tile("C", "absent"), "not in the word")

    games_played = 0
    wins_by_guesses = [0] * (MAX_GUESSES + 1)  # index 0 is never used

    while True:
        result = play_game(answers, allowed_words)
        games_played += 1
        if result is not None:
            wins_by_guesses[result] += 1

        show_stats(games_played, wins_by_guesses)
        if not ask_yes_no("Play again? (y/n): "):
            break

    print("Thanks for playing!")


# This line means: only start the game if this file was run directly
# (python step08_wordle.py). If another program imports this file to
# borrow its functions, such as check_guess, the game won't start.
if __name__ == "__main__":
    main()
# ------------------------------------------------------------------------------
