# ============================================================
# Ontario Tech University | Student Learning Support (SLS)
# Teaching and Learning Centre · Coding and Programming
# ------------------------------------------------------------
# File:        step06_colour.py
# Topic:       Building Wordle in Python (C&P Primers)
# Description: Step 6 of 8. Green, yellow and grey tiles using
#              ANSI colour codes, with a plain-text fallback.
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
STEP 6 of 8: Green, yellow and grey tiles

Real Wordle shows its clues as coloured tiles: green for the right spot,
yellow for the wrong spot, grey for not in the word. Terminals can show
colour too, using "ANSI escape codes": special bits of text that the
terminal doesn't print, but treats as instructions like "make the
background green from here on".

New ideas in this step:
  - escape characters in strings (\\033 is the ESC character)
  - a dictionary that maps each result to a colour code
  - a "switch" constant (USE_COLOUR) so one program can run two ways
  - print(..., end="") and building output from small pieces

Run it:
  python step06_colour.py

If you see strange text like [30;42m instead of colours, your editor's
output window doesn't understand ANSI codes (IDLE is one of these). Run
the file from a terminal, or set USE_COLOUR = False below.
"""

# ---- NEW IN STEP 6 -----------------------------------------------------------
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
# ------------------------------------------------------------------------------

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


# ---- CHANGED IN STEP 6 -------------------------------------------------------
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
# ------------------------------------------------------------------------------


def show_board(history):
    print()
    for guess, results in history:
        print("   " + show_row(guess, results))
    print()


print("Welcome to Wordle!")
print(f"I'm thinking of a 5-letter word. You have {MAX_GUESSES} guesses.")

# ---- CHANGED IN STEP 6 -------------------------------------------------------
# Show the key using the tiles themselves. print(..., end="") prints
# without starting a new line, so the next print carries on the same line.
print("  ", end="")
print(show_tile("A", "correct"), "right spot   ", end="")
print(show_tile("B", "present"), "wrong spot   ", end="")
print(show_tile("C", "absent"), "not in the word")
# ------------------------------------------------------------------------------

history = []

for turn in range(1, MAX_GUESSES + 1):
    guess = get_guess(turn)

    results = check_guess(guess, SECRET)
    history.append((guess, results))
    show_board(history)

    if guess == SECRET:
        print(f"You got it in {turn}!")
        break
else:
    print(f"Out of guesses. The word was {SECRET}.")

# It looks like Wordle now. But by guess 4 or 5 it's hard to remember which
# letters you've already ruled out. Next step: an on-screen keyboard.
