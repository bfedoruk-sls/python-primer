# ============================================================
# Ontario Tech University | Student Learning Support (SLS)
# Teaching and Learning Centre · Coding and Programming
# ------------------------------------------------------------
# File:        step07_keyboard.py
# Topic:       Building Wordle in Python (C&P Primers)
# Description: Step 7 of 8. An on-screen keyboard that keeps
#              the best result for every letter tried.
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
STEP 7 of 8: An on-screen keyboard

By guess 4 or 5, it's hard to remember which letters you've ruled out.
Real Wordle solves this with a keyboard under the board: every letter
you've tried is coloured with the best thing you know about it.

"Best" matters. Say an early guess puts T in the wrong spot, so T comes
back yellow. A later guess puts T in the right spot, and it's green. The
keyboard should show T as green from then on, and never go back to
yellow, even if a later guess has a T in the wrong spot again. A letter's colour only ever
moves up: grey, then yellow, then green.

New ideas in this step:
  - a dictionary that grows as the game goes on (letter -> best result)
  - ranking values with another dictionary, and comparing the ranks
  - "in" on a dictionary: does this key exist yet?
  - nested loops: rows of the keyboard, then letters in each row
  - passing a dictionary into a function that changes it

Run it:
  python step07_keyboard.py

If you see strange text like [30;42m instead of colours, your editor's
output window doesn't understand ANSI codes (IDLE is one of these). Run
the file from a terminal, or set USE_COLOUR = False below.
"""

import os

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

SECRET = "PRINT"
MAX_GUESSES = 6
WORD_LENGTH = 5

ALLOWED_WORDS = set("""
    ABOUT ADIEU AFTER AGAIN ALARM ALONE APPLE ARISE AROSE AUDIO BEACH BLACK
    BOARD BRAIN BREAD BRICK BRING CHAIR CHALK CHART CLASS CLEAN CLOCK CLOUD
    COUNT CRANE CRASH DEBUG DRINK EARTH ERROR EVERY FIELD FIRST FLAME FRUIT
    GHOST GRAPH GREAT GREEN GUESS HEART HOUSE IDEAL INDEX INPUT IRATE LATER
    LEARN LEMON LIGHT LOGIC LUNCH MAGIC MONEY MOUSE MUSIC NIGHT NOISE OCEAN
    PAINT PAPER PARTY PIANO PILOT PLANT POINT POWER PRICE PRIDE PRIME PRINT
    PRIZE QUERY QUICK QUIET RADIO RAISE REACT RIGHT ROAST ROBOT ROUND SCORE
    SHAPE SHIRT SLATE SMART SOUND SPACE SPEED SPORT STAGE STARE START STONE
    STORM STUDY TABLE TEACH THING THINK THREE TIGER TIMER TOKEN TOTAL TOUCH
    TRACE TRAIN TRUST UNTIL VALID VALUE VIDEO VOICE WATER WHEEL WHITE WORLD
    WRITE YOUNG
""".split())


def get_guess(turn):
    while True:
        guess = input(f"Guess {turn} of {MAX_GUESSES}: ").strip().upper()

        if len(guess) != WORD_LENGTH:
            print(f"  Please type exactly {WORD_LENGTH} letters.")
            continue
        if not guess.isalpha():
            print("  Letters only, please.")
            continue
        if guess not in ALLOWED_WORDS:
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


# ---- NEW IN STEP 7 -----------------------------------------------------------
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
# ------------------------------------------------------------------------------


print("Welcome to Wordle!")
print(f"I'm thinking of a 5-letter word. You have {MAX_GUESSES} guesses.")

# Show the key using the tiles themselves. print(..., end="") prints
# without starting a new line, so the next print carries on the same line.
print("  ", end="")
print(show_tile("A", "correct"), "right spot   ", end="")
print(show_tile("B", "present"), "wrong spot   ", end="")
print(show_tile("C", "absent"), "not in the word")

history = []

# ---- CHANGED IN STEP 7 -------------------------------------------------------
letter_status = {}  # starts empty: we know nothing about any letter yet
# ------------------------------------------------------------------------------

for turn in range(1, MAX_GUESSES + 1):
    guess = get_guess(turn)

    results = check_guess(guess, SECRET)
    history.append((guess, results))
    show_board(history)

    # ---- CHANGED IN STEP 7 ---------------------------------------------------
    update_keyboard(letter_status, guess, results)
    show_keyboard(letter_status)
    # --------------------------------------------------------------------------

    if guess == SECRET:
        print(f"You got it in {turn}!")
        break
else:
    print(f"Out of guesses. The word was {SECRET}.")

# That's the whole game. Next step: polish. A random word each game, a real
# word list read from files, and the chance to play again.
