# ============================================================
# Ontario Tech University | Student Learning Support (SLS)
# Teaching and Learning Centre · Coding and Programming
# ------------------------------------------------------------
# File:        step05_valid_guesses.py
# Topic:       Building Wordle in Python (C&P Primers)
# Description: Step 5 of 8. Accepts only real five-letter
#              words, asking again in a loop and checking a
#              set.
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
STEP 5 of 8: Only accepting real words

At the end of step 4, a guess like "hi" wasted a turn and "PRINTER"
crashed the whole program. Real Wordle refuses a bad guess politely and
lets you try again, without using up a turn.

A guess is accepted only if it:
  1. is exactly 5 characters long,
  2. is made only of letters (no digits, spaces or punctuation), and
  3. is a real word, meaning it's on our list of allowed words.

New ideas in this step:
  - validating input in a loop: keep asking until it's acceptable
  - while True, with return to get out
  - sets, and why "in" is fast on a set
  - str.isalpha()
  - splitting one long string into a list of words with .split()

Run it:
  python step05_valid_guesses.py
"""

SECRET = "PRINT"
MAX_GUESSES = 6

# ---- NEW IN STEP 5 -----------------------------------------------------------
WORD_LENGTH = 5

# A short list of words the game will accept as guesses. In step 8 we'll
# read thousands of words from a file instead; for now a few dozen common
# words is enough to play with.
#
# Writing the words in one big string and calling .split() is a quick way
# to make a list: .split() with no argument cuts the text wherever there's
# whitespace (spaces or new lines).
#
# Then set(...) turns that list into a set. A set is an unordered
# collection with no duplicates. Its big advantage: checking
# "word in ALLOWED_WORDS" is instant for a set, however large it gets,
# while a list has to be searched one item at a time.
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


# Keep asking until the player types an acceptable guess, then return it.
#
# "while True" loops forever on purpose. The only ways out are the
# return statement (a good guess) or the program ending. Each "continue"
# jumps straight back to the top of the loop to ask again.
def get_guess(turn):
    while True:
        guess = input(f"Guess {turn} of {MAX_GUESSES}: ").strip().upper()

        if len(guess) != WORD_LENGTH:
            print(f"  Please type exactly {WORD_LENGTH} letters.")
            continue
        if not guess.isalpha():
            # isalpha() is True only if every character is a letter.
            print("  Letters only, please.")
            continue
        if guess not in ALLOWED_WORDS:
            print(f"  {guess} isn't in my word list. Try another word.")
            continue

        # If we get here, every check passed.
        return guess
# ------------------------------------------------------------------------------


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


def show_row(guess, results):
    pieces = []
    for letter, result in zip(guess, results):
        if result == "correct":
            pieces.append(f"[{letter}]")
        elif result == "present":
            pieces.append(f"({letter})")
        else:
            pieces.append(f" {letter.lower()} ")
    return " ".join(pieces)


def show_board(history):
    print()
    for guess, results in history:
        print("   " + show_row(guess, results))
    print()


print("Welcome to Wordle!")
print(f"I'm thinking of a 5-letter word. You have {MAX_GUESSES} guesses.")
print("  [A] = right letter, right spot")
print("  (A) = right letter, wrong spot")
print("   a  = not in the word")

history = []

for turn in range(1, MAX_GUESSES + 1):
    # ---- CHANGED IN STEP 5 ---------------------------------------------------
    # All the asking and checking now lives in get_guess(). By the time
    # we get a word back, we know it's a valid five-letter word, so
    # check_guess can never crash on it.
    guess = get_guess(turn)
    # --------------------------------------------------------------------------

    results = check_guess(guess, SECRET)
    history.append((guess, results))
    show_board(history)

    if guess == SECRET:
        print(f"You got it in {turn}!")
        break
else:
    print(f"Out of guesses. The word was {SECRET}.")

# The game works, but brackets aren't very Wordle. Next step: colour.
