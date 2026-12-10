# ============================================================
# Ontario Tech University | Student Learning Support (SLS)
# Teaching and Learning Centre · Coding and Programming
# ------------------------------------------------------------
# File:        step04_six_guesses.py
# Topic:       Building Wordle in Python (C&P Primers)
# Description: Step 4 of 8. The game loop: six guesses, the
#              board so far, break on a win, for-else on a
#              loss.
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
STEP 4 of 8: Six guesses (the game loop)

Now it starts to feel like Wordle. The player gets up to six guesses.
After each one, we show every guess so far, so they can use the clues.
If they get the word, they win and the game stops early. If all six
guesses are used up, they lose and we reveal the word.

Almost every game ever written has this shape, called a game loop:
  repeat:
    get input from the player
    update what the game knows
    show the player what changed
    stop if the game is over

New ideas in this step:
  - a for loop that counts turns, with range(start, stop)
  - break, to leave a loop early
  - for ... else: code that runs only if the loop was NOT broken out of
  - a list of tuples, to remember the history of the game
  - unpacking a tuple straight into two variables

Run it:
  python step04_six_guesses.py
"""

SECRET = "PRINT"

# ---- NEW IN STEP 4 -----------------------------------------------------------
MAX_GUESSES = 6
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


# ---- NEW IN STEP 4 -----------------------------------------------------------
# Show every guess made so far.
#
# history is a list of tuples. A tuple is like a small list that can't be
# changed, written with round brackets. Each one holds a guess and its
# results together, for example:
#   [("SLATE", ["absent", "absent", "absent", "present", "absent"]),
#    ("TRAIN", [...])]
def show_board(history):
    print()
    # "for guess, results in history" takes each tuple apart as it goes:
    # the first item goes into guess and the second into results.
    for guess, results in history:
        print("   " + show_row(guess, results))
    print()
# ------------------------------------------------------------------------------


print("Welcome to Wordle!")
print(f"I'm thinking of a 5-letter word. You have {MAX_GUESSES} guesses.")
print("  [A] = right letter, right spot")
print("  (A) = right letter, wrong spot")
print("   a  = not in the word")

# ---- CHANGED IN STEP 4 -------------------------------------------------------
history = []

# range(1, MAX_GUESSES + 1) counts 1, 2, 3, 4, 5, 6.
# (range stops just BEFORE its second number, hence the + 1.)
for turn in range(1, MAX_GUESSES + 1):
    guess = input(f"Guess {turn} of {MAX_GUESSES}: ").strip().upper()

    results = check_guess(guess, SECRET)
    history.append((guess, results))
    show_board(history)

    if guess == SECRET:
        print(f"You got it in {turn}!")
        break  # leave the loop now; no more guesses needed
else:
    # This "else" belongs to the for loop, not to an if. It runs only if
    # the loop finished all its turns WITHOUT hitting break, which here
    # means the player used every guess and never got the word.
    print(f"Out of guesses. The word was {SECRET}.")
# ------------------------------------------------------------------------------

# Try typing "hi" as a guess: the game scores two letters and you lose a
# turn. Now try "PRINTER": the program crashes with an IndexError, because
# check_guess asks for letter 6 of a 5-letter secret word. Next step: only
# accept real five-letter words.
