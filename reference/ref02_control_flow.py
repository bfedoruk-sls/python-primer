# ============================================================
# Ontario Tech University | Student Learning Support (SLS)
# Teaching and Learning Centre · Coding and Programming
# ------------------------------------------------------------
# File:        ref02_control_flow.py
# Topic:       Python control flow (C&P Primers)
# Description: Self-study reference: if/elif/else, and/or/not,
#              for and while loops, break, continue, for-else.
# Author:      Benjamin D. Fedoruk
# Contact:     Benjamin.Fedoruk@ontariotechu.ca
# Created:     2026-12-09
# License:     SPDX-License-Identifier: MIT  (see LICENSE)
#
# This is a learning resource, not an assignment solution.
# Do not submit it, or adapt it and submit it, as your own work.
# ============================================================
"""
C&P Primers: Python Reference 2
Making decisions and repeating things

This file isn't taught during the session. It covers the control flow
the Wordle build uses. Run it and read the comments alongside the output.

  python ref02_control_flow.py

Sections:
  1. if / elif / else, and comparisons
  2. Combining conditions with and, or, not
  3. for loops and range()
  4. while loops
  5. break, continue, and for ... else
  6. The "keep asking until it's valid" pattern
  7. The game-loop pattern

Python uses INDENTATION (normally 4 spaces) to show which lines belong
inside an if or a loop. There are no curly braces. Everything indented
under a line ending in a colon : belongs to it.
"""

# ----------------------------------------------------------------------------
# 1. if / elif / else, and comparisons
# ----------------------------------------------------------------------------
print("1. Decisions")

# Comparisons give True or False:
#   ==  equal          !=  not equal
#   <   less than      <=  less than or equal
#   >   greater than   >=  greater than or equal
# Note: = assigns a value, == compares two values. Mixing them up is a
# classic mistake; Python will usually stop you with a SyntaxError.

guesses_used = 4

# Python checks each condition from the top and runs the FIRST block
# whose condition is True. elif means "else if". The final else runs
# only if nothing above it matched. elif and else are both optional.
if guesses_used == 1:
    print("   Genius!")
elif guesses_used <= 3:
    print("   Impressive.")
elif guesses_used <= 5:
    print("   Nice work.")   # this one runs, because 4 <= 5
else:
    print("   Phew!")
print()

# ----------------------------------------------------------------------------
# 2. Combining conditions with and, or, not
# ----------------------------------------------------------------------------
print("2. and / or / not")

guess = "CRANE"
# and: both sides must be True
print("   5 letters AND all letters:", len(guess) == 5 and guess.isalpha())
# or: at least one side must be True
print("   starts with C OR ends with Z:", guess[0] == "C" or guess[-1] == "Z")
# not: flips True and False
print("   not all letters:", not guess.isalpha())

# Python stops checking as soon as it knows the answer ("short-circuit").
# Here, if the guess were empty, guess[0] would crash. The len() check
# comes first, so for an empty string Python never gets as far as guess[0].
empty = ""
print("   safe check on an empty guess:", len(empty) > 0 and empty[0] == "C")
print()

# ----------------------------------------------------------------------------
# 3. for loops and range()
# ----------------------------------------------------------------------------
print("3. for loops")

# A for loop runs once for each item in something you can step through:
# a string (each letter), a list (each item), a range (each number)...
for letter in "PRINT":
    print("   letter:", letter)

# range(stop) counts from 0 up to, but NOT including, stop.
# range(start, stop) starts somewhere else. range(start, stop, step) skips.
print("   range(5):        ", list(range(5)))
print("   range(1, 7):     ", list(range(1, 7)))
print("   range(0, 10, 2): ", list(range(0, 10, 2)))

# Use range when you need the POSITION, not just the item:
word = "PRINT"
for i in range(len(word)):
    print(f"   position {i} holds {word[i]}")
print()

# ----------------------------------------------------------------------------
# 4. while loops
# ----------------------------------------------------------------------------
print("4. while loops")

# A while loop repeats AS LONG AS its condition is True. Use it when you
# don't know in advance how many times you'll go round.
lives = 3
while lives > 0:
    print(f"   {lives} lives left")
    lives -= 1          # same as lives = lives - 1
print("   game over")
# If nothing inside the loop ever makes the condition False, it runs
# forever. If that happens, press Ctrl+C to stop the program.
print()

# ----------------------------------------------------------------------------
# 5. break, continue, and for ... else
# ----------------------------------------------------------------------------
print("5. break / continue / else")

# continue: skip the rest of THIS time round, go straight to the next.
# break:    leave the loop completely, right now.
for word in ["APPLE", "12345", "TRAIN", "PRINT", "LEMON"]:
    if not word.isalpha():
        print(f"   skipping {word}")
        continue
    if word == "PRINT":
        print("   found PRINT, stopping")
        break
    print(f"   checked {word}")

# A for loop can have an else. It runs only if the loop ended normally,
# meaning it was NOT stopped by break. Wordle uses this for "you ran out
# of guesses": if we never broke out with a win, the else runs.
for word in ["APPLE", "LEMON"]:
    if word == "PRINT":
        print("   found it")
        break
else:
    print("   went through the whole list without finding PRINT")
print()

# ----------------------------------------------------------------------------
# 6. The "keep asking until it's valid" pattern
# ----------------------------------------------------------------------------
print("6. Input validation")

# while True loops forever ON PURPOSE. The only way out is break (or
# return, inside a function). Each check that fails uses continue to go
# back and ask again. Only a good answer reaches the break.
while True:
    answer = input("   Type a 5-letter word: ").strip().upper()
    if len(answer) != 5:
        print("     That's not 5 letters.")
        continue
    if not answer.isalpha():
        print("     Letters only.")
        continue
    break
print(f"   Thanks, {answer} is a valid guess.")
print()

# ----------------------------------------------------------------------------
# 7. The game-loop pattern
# ----------------------------------------------------------------------------
print("7. A tiny game loop")

# Nearly every game has this shape:
#   repeat:  get input -> update the game -> show the result -> stop if over
# Here's a guess-the-number game with three tries, using every idea above.
SECRET_NUMBER = 4
for attempt in range(1, 4):
    text = input(f"   Guess my number from 1 to 9 (try {attempt} of 3): ").strip()
    if not text.isdigit():
        print("     That isn't a number, so it counts as a miss.")
        continue
    number = int(text)
    if number == SECRET_NUMBER:
        print("     Got it!")
        break
    elif number < SECRET_NUMBER:
        print("     Higher.")
    else:
        print("     Lower.")
else:
    print(f"   Out of tries. It was {SECRET_NUMBER}.")
