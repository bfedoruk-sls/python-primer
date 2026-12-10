# ============================================================
# Ontario Tech University | Student Learning Support (SLS)
# Teaching and Learning Centre · Coding and Programming
# ------------------------------------------------------------
# File:        step03_real_scoring.py
# Topic:       Building Wordle in Python (C&P Primers)
# Description: Step 3 of 8. The real scoring rules for
#              repeated letters, using two passes and a
#              dictionary of counts.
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
STEP 3 of 8: Getting repeated letters right

Step 2's check had a bug. Guess TOTAL when the word is PRINT, and both
T's come back "present", as if PRINT had two T's. It only has one.

The real Wordle rule is that each letter of the secret word can only
"pay out" once. PRINT has one T, so at most one T in your guess can be
marked correct or present. Any extra T's are absent.

The fix is to score the guess in two passes:
  1. First, mark every letter that is in exactly the right spot.
     Each of those uses up that letter of the secret word.
  2. Then go through the rest, and only mark a letter "present" if the
     secret word still has an unused copy of it. Use that copy up.

To keep track of "unused copies" we count the letters, using a
dictionary.

New ideas in this step:
  - dictionaries: looking a value up by a key (here, letter -> count)
  - .get(key, default) for keys that might not be there yet
  - range() and indexes, for when you need to know the position
  - building a list of a fixed size with [value] * n
  - why "it works on my test" isn't the same as "it's correct"

Run it:
  python step03_real_scoring.py
"""

SECRET = "PRINT"


# ---- CHANGED IN STEP 3 -------------------------------------------------------
# The old, simple version, kept here only so we can compare the two.
def check_guess_simple(guess, secret):
    results = []
    for g, s in zip(guess, secret):
        if g == s:
            results.append("correct")
        elif g in secret:
            results.append("present")
        else:
            results.append("absent")
    return results


# The real Wordle rules.
def check_guess(guess, secret):
    # Start by assuming every letter is absent. [x] * 5 makes a list of
    # five copies of x: ["absent", "absent", "absent", "absent", "absent"].
    results = ["absent"] * len(guess)

    # unused will count the letters of the secret word that haven't been
    # "used up" by the guess yet, e.g. for PRINT:
    #   {"P": 1, "R": 1, "I": 1, "N": 1, "T": 1}
    # A dictionary stores pairs of key -> value. Here the key is a letter
    # and the value is how many copies of it are left.
    unused = {}

    # Pass 1: find the letters in exactly the right spot.
    # We need the position number i this time, so we loop over range():
    # range(5) gives 0, 1, 2, 3, 4.
    for i in range(len(guess)):
        if guess[i] == secret[i]:
            results[i] = "correct"
        else:
            # This letter of the secret wasn't matched in place, so it's
            # still available for a "present" later. Count it.
            # .get(letter, 0) means "the current count, or 0 if this
            # letter isn't in the dictionary yet".
            letter = secret[i]
            unused[letter] = unused.get(letter, 0) + 1

    # Pass 2: for the letters that weren't correct, is there an unused
    # copy somewhere else in the secret word?
    for i in range(len(guess)):
        if results[i] == "correct":
            continue  # already dealt with in pass 1; skip to the next i
        letter = guess[i]
        if unused.get(letter, 0) > 0:
            results[i] = "present"
            unused[letter] -= 1  # use that copy up

    return results
# ------------------------------------------------------------------------------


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


# ---- NEW IN STEP 3 -----------------------------------------------------------
# Before the game starts, show the difference between the two versions
# on the guess that broke step 2.
print("Checking TOTAL against PRINT:")
print("  simple version:", show_row("TOTAL", check_guess_simple("TOTAL", SECRET)))
print("  real version:  ", show_row("TOTAL", check_guess("TOTAL", SECRET)))
print()
# ------------------------------------------------------------------------------

print("Welcome to Wordle!")
print("I'm thinking of a 5-letter word.")
print("  [A] = right letter, right spot")
print("  (A) = right letter, wrong spot")
print("   a  = not in the word")

guess = input("Your guess: ").strip().upper()

results = check_guess(guess, SECRET)
print(show_row(guess, results))

if guess == SECRET:
    print("You got it!")
else:
    print(f"Not quite. The word was {SECRET}.")

# The scoring is now the real thing. Next step: six guesses instead of one.
