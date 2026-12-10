# ============================================================
# Ontario Tech University | Student Learning Support (SLS)
# Teaching and Learning Centre · Coding and Programming
# ------------------------------------------------------------
# File:        ref05_files_random_colour.py
# Topic:       Python files and randomness (C&P Primers)
# Description: Self-study reference: files, pathlib,
#              try/except, the random module and ANSI colour.
# Author:      Benjamin D. Fedoruk
# Contact:     Benjamin.Fedoruk@ontariotechu.ca
# Created:     2026-12-09
# License:     SPDX-License-Identifier: MIT  (see LICENSE)
#
# This is a learning resource, not an assignment solution.
# Do not submit it, or adapt it and submit it, as your own work.
# ============================================================
"""
C&P Primers: Python Reference 5
Files, random choices, error handling and terminal colour

This file isn't taught during the session. It covers the tools that the
finished game (step 8) uses to read its word lists and pick a word.

  python ref05_files_random_colour.py

Sections:
  1. Writing and reading text files
  2. Finding files next to your program with pathlib
  3. try / except: handling errors politely
  4. Random numbers and random choices
  5. Colour in the terminal with ANSI codes
"""

import os
import random
from pathlib import Path

# ----------------------------------------------------------------------------
# 1. Writing and reading text files
# ----------------------------------------------------------------------------
print("1. Files")

# open(filename, mode) opens a file. The modes we need:
#   "r"  read (the default)   "w"  write, replacing what's there
#   "a"  append to the end
#
# "with open(...) as f:" closes the file for you when the block ends,
# even if an error happens part way through. Always prefer it.
demo_file = Path(__file__).parent / "ref05_demo_words.txt"

with open(demo_file, "w", encoding="utf-8") as f:
    f.write("# a comment line\n")
    f.write("CRANE\n")
    f.write("\n")                    # a blank line, on purpose
    f.write("slate\n")
    f.write("PRINT\n")

# Reading it back, one line at a time. Each line still has its "\n" on
# the end, so we strip() it. Then we skip blanks and comments, and
# upper-case everything so the list is consistent.
words = []
with open(demo_file, encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line == "" or line.startswith("#"):
            continue
        words.append(line.upper())
print("   words read:", words)

# Other ways to read:
#   f.read()       the whole file as one string
#   f.readlines()  a list of lines (each still ending in "\n")

demo_file.unlink()                   # delete the demo file again
print()

# ----------------------------------------------------------------------------
# 2. Finding files next to your program with pathlib
# ----------------------------------------------------------------------------
print("2. pathlib")

# A plain name like open("answers.txt") looks in the CURRENT folder,
# which is wherever you ran the command from, not necessarily where the
# .py file is. That's a very common source of "file not found" errors.
#
# __file__ is the path of this .py file. Path(__file__).parent is its
# folder. The / operator joins a folder and a file name into a path.
here = Path(__file__).parent
print("   this file's folder:", here)
# .parent again goes up one more folder, so this finds the word list in
# the session folder next to this one.
answers_path = here.parent / "session" / "answers.txt"
print("   a path built from it:", answers_path)
print("   does it exist?", answers_path.exists())
print()

# ----------------------------------------------------------------------------
# 3. try / except: handling errors politely
# ----------------------------------------------------------------------------
print("3. try / except")

# Some errors are expected: a file might be missing, or a player might
# type "six" when you asked for a number. try runs the code; if a
# particular error happens, the matching except block runs instead of the
# program crashing.
try:
    with open(here / "no_such_file.txt", encoding="utf-8") as f:
        f.read()
except FileNotFoundError:
    print("   That file doesn't exist, but we carried on anyway.")

for text in ["6", "six"]:
    try:
        number = int(text)
        print(f"   {text!r} -> {number}")
    except ValueError:
        print(f"   {text!r} isn't a whole number")

# Catch only the errors you expect and know how to handle. A bare
# "except:" with no error type hides real bugs as well.
print()

# ----------------------------------------------------------------------------
# 4. Random numbers and random choices
# ----------------------------------------------------------------------------
print("4. random")

answers = ["CRANE", "SLATE", "PRINT", "TRAIN", "LEMON"]
print("   random.choice:", random.choice(answers))     # one item
print("   random.randint(1, 6):", random.randint(1, 6))  # 1 to 6 inclusive
print("   random.sample(answers, 2):", random.sample(answers, 2))

shuffled = answers[:]                # [:] makes a copy of the list
random.shuffle(shuffled)             # shuffles in place
print("   shuffled copy:", shuffled)

# random.seed(n) makes the "random" sequence repeat exactly. That's very
# useful for testing: the same seed gives the same choices every run.
random.seed(2026)
first = random.choice(answers)
random.seed(2026)
second = random.choice(answers)
print(f"   with seed 2026, twice: {first} and {second}")
print()

# ----------------------------------------------------------------------------
# 5. Colour in the terminal with ANSI codes
# ----------------------------------------------------------------------------
print("5. Colour")

# Most terminals understand ANSI escape codes: text starting with the ESC
# character ("\033") that changes colours instead of being printed.
#   "\033[" + numbers separated by ; + "m"
# Text colours:        30 black  31 red  32 green  33 yellow  34 blue  97 white
# Background colours:  40 black  41 red  42 green  43 yellow  44 blue  100 grey
# "\033[0m" resets everything back to normal. Always reset afterwards,
# or the colour leaks into everything printed later.
#
# On older Windows consoles, this empty system command switches colour
# support on. IDLE's output window doesn't support ANSI codes at all, so
# run this file from a terminal to see the colours.
os.system("")

RESET = "\033[0m"
print("   " + "\033[30;42m GREEN " + RESET + " " +
      "\033[30;43m YELLOW " + RESET + " " +
      "\033[97;100m GREY " + RESET)
print("   " + "\033[1m" + "bold text" + RESET + " and normal text")
