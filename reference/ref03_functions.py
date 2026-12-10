# ============================================================
# Ontario Tech University | Student Learning Support (SLS)
# Teaching and Learning Centre · Coding and Programming
# ------------------------------------------------------------
# File:        ref03_functions.py
# Topic:       Python functions (C&P Primers)
# Description: Self-study reference: parameters, return
#              values, defaults, scope, and __name__.
# Author:      Benjamin D. Fedoruk
# Contact:     Benjamin.Fedoruk@ontariotechu.ca
# Created:     2026-12-09
# License:     SPDX-License-Identifier: MIT  (see LICENSE)
#
# This is a learning resource, not an assignment solution.
# Do not submit it, or adapt it and submit it, as your own work.
# ============================================================
"""
C&P Primers: Python Reference 3
Functions

This file isn't taught during the session. It covers how functions work
in Python, which the Wordle build relies on from step 2 onwards.

  python ref03_functions.py

Sections:
  1. Defining and calling a function
  2. Parameters and return values
  3. Returning more than one value
  4. Default parameter values, and keyword arguments
  5. Scope: variables inside vs outside a function
  6. Functions that change a list or dictionary you pass in
  7. Docstrings
  8. if __name__ == "__main__"
"""

# ----------------------------------------------------------------------------
# 1. Defining and calling a function
# ----------------------------------------------------------------------------
# def gives a name to a block of code. Defining a function doesn't run
# it; calling it (the name followed by brackets) does.

def say_welcome():
    print("   Welcome to Wordle!")

print("1. Calling a function")
say_welcome()
say_welcome()   # functions can be called as many times as you like
print()

# ----------------------------------------------------------------------------
# 2. Parameters and return values
# ----------------------------------------------------------------------------
# Parameters are the inputs listed in the brackets. return sends a value
# back to wherever the function was called. A function without a return
# gives back None.

def count_letter(word, letter):
    total = 0
    for ch in word:
        if ch == letter:
            total += 1
    return total

print("2. Parameters and return")
n = count_letter("LEVEL", "E")       # the returned value is stored in n
print("   E appears in LEVEL", n, "times")
print("   L appears in LEVEL", count_letter("LEVEL", "L"), "times")

# return also ENDS the function immediately. Code after it doesn't run.
def first_vowel(word):
    for ch in word:
        if ch in "AEIOU":
            return ch    # leave as soon as we find one
    return None          # only reached if there were no vowels

print("   first vowel of PRINT:", first_vowel("PRINT"))
print("   first vowel of RHYTHM:", first_vowel("RHYTHM"))
print()

# ----------------------------------------------------------------------------
# 3. Returning more than one value
# ----------------------------------------------------------------------------
# Return several values separated by commas, and Python packs them into a
# tuple. The caller can unpack them straight into separate variables.

def vowels_and_consonants(word):
    vowels = 0
    for ch in word:
        if ch in "AEIOU":
            vowels += 1
    return vowels, len(word) - vowels

print("3. Returning two values")
v, c = vowels_and_consonants("AUDIO")
print(f"   AUDIO has {v} vowels and {c} consonant")
print()

# ----------------------------------------------------------------------------
# 4. Default parameter values, and keyword arguments
# ----------------------------------------------------------------------------
# A parameter with = value has a default, used when the caller leaves it
# out. Callers can also name the arguments, which makes calls easier to
# read and lets them skip earlier defaults.

def show_word(word, spaced=False, lowercase=False):
    if lowercase:
        word = word.lower()
    if spaced:
        word = " ".join(word)
    print("   " + word)

print("4. Defaults and keywords")
show_word("PRINT")
show_word("PRINT", True)
show_word("PRINT", lowercase=True)
show_word("PRINT", spaced=True, lowercase=True)
print()

# ----------------------------------------------------------------------------
# 5. Scope: variables inside vs outside a function
# ----------------------------------------------------------------------------
# A variable created inside a function exists only inside it (it's
# "local"). Each call gets fresh local variables. A function CAN read a
# variable from outside (a "global"), which is how our functions use
# constants like MAX_GUESSES. Assigning to that name inside the function
# makes a new local variable instead; the outside one isn't changed.

MAX_GUESSES = 6

def guesses_left(used):
    remaining = MAX_GUESSES - used   # reading a global is fine
    return remaining

def try_to_change_it():
    MAX_GUESSES = 100                # a NEW local variable, not the global
    return MAX_GUESSES

print("5. Scope")
print("   guesses_left(2):", guesses_left(2))
print("   try_to_change_it():", try_to_change_it())
print("   MAX_GUESSES is still:", MAX_GUESSES)
# The local "remaining" doesn't exist out here. Uncomment to see the error:
# print(remaining)
print()

# ----------------------------------------------------------------------------
# 6. Functions that change a list or dictionary you pass in
# ----------------------------------------------------------------------------
# When you pass a list or dictionary to a function, the function gets the
# SAME object, not a copy. If it changes that object (append, add a key,
# change an item), the caller sees the change. Wordle's update_keyboard()
# works this way.
#
# Numbers and strings can't be changed in place, so a function can't
# change the caller's number or string. It has to return a new value.

def add_guess(history, guess):
    history.append(guess)    # changes the caller's list

def shout(text):
    text = text.upper()      # makes a new local string; caller unaffected
    return text

print("6. Changing what was passed in")
my_history = ["SLATE"]
add_guess(my_history, "TRAIN")
print("   history after add_guess:", my_history)

word = "print"
shout(word)
print("   word after shout(word):", word, "(unchanged)")
word = shout(word)
print("   word = shout(word):", word)
print()

# ----------------------------------------------------------------------------
# 7. Docstrings
# ----------------------------------------------------------------------------
# A string on the first line of a function describes what it does. Tools
# and editors show it when you hover over the function, and help() prints
# it.

def is_valid_guess(text):
    """Return True if text is exactly five letters, otherwise False."""
    return len(text) == 5 and text.isalpha()

print("7. Docstrings")
print("   is_valid_guess('CRANE'):", is_valid_guess("CRANE"))
print("   is_valid_guess('CR4NE'):", is_valid_guess("CR4NE"))
print("   the docstring says:", is_valid_guess.__doc__)
print()

# ----------------------------------------------------------------------------
# 8. if __name__ == "__main__"
# ----------------------------------------------------------------------------
# Every Python file has a built-in variable __name__. When you run the
# file directly, it's "__main__". When another file imports this one, it's
# the file's name instead. So code under this if runs only when the file
# is run directly, not when someone imports it to borrow its functions.

print("8. __name__")
print("   __name__ is", repr(__name__))

if __name__ == "__main__":
    print("   This file was run directly.")
