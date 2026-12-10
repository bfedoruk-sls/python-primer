# ============================================================
# Ontario Tech University | Student Learning Support (SLS)
# Teaching and Learning Centre · Coding and Programming
# ------------------------------------------------------------
# File:        ref01_basics_and_io.py
# Topic:       Python basics (C&P Primers)
# Description: Self-study reference: variables and types,
#              print and f-strings, string methods, input().
# Author:      Benjamin D. Fedoruk
# Contact:     Benjamin.Fedoruk@ontariotechu.ca
# Created:     2026-12-09
# License:     SPDX-License-Identifier: MIT  (see LICENSE)
#
# This is a learning resource, not an assignment solution.
# Do not submit it, or adapt it and submit it, as your own work.
# ============================================================
"""
C&P Primers: Python Reference 1
Variables, types, printing and input

This file isn't taught during the session. It covers the Python basics
the Wordle build uses, so you can read it at your own pace. Run it and
read the comments alongside the output.

  python ref01_basics_and_io.py

Sections:
  1. Variables and the main types
  2. Printing, and f-strings
  3. String methods we use in Wordle
  4. Reading input
"""

# ----------------------------------------------------------------------------
# 1. Variables and the main types
# ----------------------------------------------------------------------------
# A variable is a name for a value. You create one by assigning to it with
# =. Python works out the type from the value; you never declare it.

word = "PRINT"     # str: text, in quotes (single or double, both work)
guesses = 6        # int: a whole number
win_rate = 0.75    # float: a number with a decimal point
playing = True     # bool: True or False (capital T and F)
secret = None      # None: "no value yet"

# type() tells you what type a value is.
print("1. Types")
print("  ", word, type(word))
print("  ", guesses, type(guesses))
print("  ", win_rate, type(win_rate))
print("  ", playing, type(playing))
print("  ", secret, type(secret))

# A name written in CAPITALS is a convention meaning "constant": set once,
# never changed. Python doesn't enforce it, but other programmers rely on it.
MAX_GUESSES = 6

# Converting between types:
#   int("6")   -> 6        str(6)    -> "6"
#   float("2") -> 2.0      int(2.9)  -> 2 (cuts off, doesn't round)
print("   int('6') + 1 =", int("6") + 1)
print("   str(6) + '1' =", str(6) + "1")
print()

# ----------------------------------------------------------------------------
# 2. Printing, and f-strings
# ----------------------------------------------------------------------------
print("2. Printing")

# print() with several values puts a space between each one.
print("   You have", MAX_GUESSES, "guesses.")

# An f-string puts values straight into text. Write f before the quotes
# and the value inside { }. Any expression works inside the braces.
turn = 3
print(f"   Guess {turn} of {MAX_GUESSES}. {MAX_GUESSES - turn} left after this one.")

# end= changes what print() puts at the end. The default is a new line.
print("   one", end=" ")
print("line")

# sep= changes what goes between the values. The default is a space.
print("  ", "P", "R", "I", "N", "T", sep="-")

# Special characters inside strings start with a backslash:
#   \n  new line     \t  tab     \\  a real backslash     \"  a quote
print("   first line\n   second line")
print()

# ----------------------------------------------------------------------------
# 3. String methods we use in Wordle
# ----------------------------------------------------------------------------
print("3. String methods")

typed = "  Crane \n"
print(f"   typed:            {typed!r}")   # !r shows the quotes and spaces
print(f"   .strip():         {typed.strip()!r}")
print(f"   .upper():         {typed.strip().upper()!r}")
print(f"   .lower():         {typed.strip().lower()!r}")

# Strings never change. Methods like .upper() give you a NEW string; the
# original is untouched. That's why we write guess = guess.upper(), or
# chain the methods as we read the input.
print(f"   typed is still:   {typed!r}")

print(f"   len('PRINT'):     {len('PRINT')}")
print(f"   'PRINT'.isalpha(): {'PRINT'.isalpha()}")
print(f"   'PR1NT'.isalpha(): {'PR1NT'.isalpha()}")
print(f"   'R' in 'PRINT':   {'R' in 'PRINT'}")
print(f"   'a b c'.split():  {'a b c'.split()}")
print(f"   '-'.join(['a','b']): {'-'.join(['a', 'b'])}")
print()

# ----------------------------------------------------------------------------
# 4. Reading input
# ----------------------------------------------------------------------------
print("4. Input")

# input() shows a prompt, waits for Enter, and returns what was typed,
# ALWAYS as a string, even if the player typed a number. To do maths
# with it you must convert it with int() or float().
name = input("   What's your name? ").strip()
if name == "":
    name = "friend"   # they just pressed Enter

number_text = input("   Pick a number from 1 to 6: ").strip()

# int() crashes if the text isn't a whole number. .isdigit() lets us
# check first. (Reference 2 shows the loop that keeps asking until the
# answer is valid.)
if number_text.isdigit():
    number = int(number_text)
    print(f"   Hi {name}! Double your number is {number * 2}.")
else:
    print(f"   Hi {name}! {number_text!r} isn't a whole number, so no maths today.")
