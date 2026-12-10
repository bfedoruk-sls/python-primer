# ============================================================
# Ontario Tech University | Student Learning Support (SLS)
# Teaching and Learning Centre · Coding and Programming
# ------------------------------------------------------------
# File:        step02_letter_by_letter.py
# Topic:       Building Wordle in Python (C&P Primers)
# Description: Step 2 of 8. Checks a guess letter by letter
#              (correct, present, absent) with a first, simple
#              version of the rules.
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
STEP 2 of 8: Checking the guess one letter at a time

"Right" or "wrong" isn't how Wordle talks to you. It looks at each letter
of your guess and gives it one of three results:

  correct  the letter is in the word, in exactly this spot
  present  the letter is in the word, but somewhere else
  absent   the letter isn't in the word at all

In this step we write a function that works out those results, and a
function that shows them on screen. Our first try at the rules is the
obvious one. (Step 3 will show it has a sneaky bug.)

New ideas in this step:
  - defining your own functions with def, and returning a value
  - lists, and adding to them with .append()
  - for loops, and zip() to walk through two strings side by side
  - the "in" operator: is this letter anywhere in that string?
  - if / elif / else

Run it:
  python step02_letter_by_letter.py
"""

SECRET = "PRINT"


# ---- NEW IN STEP 2 -----------------------------------------------------------
# A function is a named, reusable piece of code. This one takes two
# strings (the guess and the secret word) and gives back a list with one
# result per letter, for example:
#   check_guess("TRAIN", "PRINT")  ->  ["present", "correct", "absent", ...]
def check_guess(guess, secret):
    results = []  # an empty list; we'll add one result per letter

    # zip() pairs up the two strings letter by letter:
    #   zip("TRAIN", "PRINT") gives ("T","P"), ("R","R"), ("A","I"), ...
    # Each time round the loop, g is a letter of the guess and s is the
    # letter of the secret word in the same position.
    for g, s in zip(guess, secret):
        if g == s:
            results.append("correct")
        elif g in secret:
            # "in" checks whether g appears ANYWHERE in the secret word.
            results.append("present")
        else:
            results.append("absent")

    # return hands the finished list back to whoever called the function.
    return results


# Turn a guess and its results into one line of text.
# Until we add colour in step 6, we mark the results with brackets:
#   [P]  correct  (right letter, right spot)
#   (T)  present  (right letter, wrong spot)
#    a   absent   (shown in lower case, no brackets)
def show_row(guess, results):
    pieces = []
    for letter, result in zip(guess, results):
        if result == "correct":
            pieces.append(f"[{letter}]")
        elif result == "present":
            pieces.append(f"({letter})")
        else:
            pieces.append(f" {letter.lower()} ")
    # " ".join(pieces) glues the list together with a space between each.
    return " ".join(pieces)
# ------------------------------------------------------------------------------


print("Welcome to Wordle!")
print("I'm thinking of a 5-letter word.")
print("  [A] = right letter, right spot")
print("  (A) = right letter, wrong spot")
print("   a  = not in the word")

guess = input("Your guess: ").strip().upper()

# ---- CHANGED IN STEP 2 -------------------------------------------------------
# Instead of only checking the whole word, we check every letter and show
# the player what we found.
results = check_guess(guess, SECRET)
print(show_row(guess, results))

if guess == SECRET:
    print("You got it!")
else:
    print(f"Not quite. The word was {SECRET}.")
# ------------------------------------------------------------------------------

# Try the guess TOTAL and look closely at the two T's.
# PRINT has only one T, but our check marks BOTH of them as present.
# That tells the player there are two T's, which is wrong. Step 3 fixes it.
