# ============================================================
# Ontario Tech University | Student Learning Support (SLS)
# Teaching and Learning Centre · Coding and Programming
# ------------------------------------------------------------
# File:        ref04_lists_dicts_sets.py
# Topic:       Python collections (C&P Primers)
# Description: Self-study reference: lists, tuples,
#              dictionaries and sets, and when to use each.
# Author:      Benjamin D. Fedoruk
# Contact:     Benjamin.Fedoruk@ontariotechu.ca
# Created:     2026-12-09
# License:     SPDX-License-Identifier: MIT  (see LICENSE)
#
# This is a learning resource, not an assignment solution.
# Do not submit it, or adapt it and submit it, as your own work.
# ============================================================
"""
C&P Primers: Python Reference 4
Lists, tuples, dictionaries and sets

This file isn't taught during the session. It covers the four ways of
grouping values that the Wordle build uses:

  list        an ordered collection you can change      ["SLATE", "TRAIN"]
  tuple       an ordered collection you can't change    ("TRAIN", 3)
  dictionary  look up a value by its key                {"T": "present"}
  set         unordered, no duplicates, fast "in"       {"PRINT", "TRAIN"}

  python ref04_lists_dicts_sets.py
"""

# ----------------------------------------------------------------------------
# 1. Lists
# ----------------------------------------------------------------------------
print("1. Lists")

guesses = ["SLATE", "TRAIN"]
guesses.append("PRINT")              # add to the end
print("   guesses:", guesses)
print("   how many:", len(guesses))

# Positions (indexes) start at 0. Negative indexes count from the end.
print("   first:", guesses[0], "  last:", guesses[-1])

# Lists can be changed in place.
guesses[0] = "CRANE"
print("   after changing item 0:", guesses)

# A list of the same value repeated: [value] * n
results = ["absent"] * 5
print("   ['absent'] * 5:", results)

# Slices take part of a list: [start:stop], stop not included.
print("   guesses[0:2]:", guesses[0:2])

# Looping, with and without positions.
for guess in guesses:
    print("   guess:", guess)
for i, guess in enumerate(guesses, start=1):
    print(f"   guess {i}: {guess}")

# Strings behave like read-only lists of letters.
word = "PRINT"
print("   word[1]:", word[1], "  word[1:4]:", word[1:4])
# word[0] = "B" would crash: strings can't be changed in place.
print()

# ----------------------------------------------------------------------------
# 2. Tuples
# ----------------------------------------------------------------------------
print("2. Tuples")

# A tuple is like a list that can't be changed. Use one to keep a few
# values together that belong as a group, like a guess and its results.
entry = ("TRAIN", ["present", "correct", "absent", "present", "present"])
print("   entry[0]:", entry[0])

# Unpacking: take a tuple apart into separate variables.
guess, result = entry
print("   unpacked guess:", guess)

# A list of tuples, unpacked as we loop, is how Wordle stores its history.
history = [("SLATE", 1), ("TRAIN", 3), ("PRINT", 5)]
for guess, correct_letters in history:
    print(f"   {guess}: {correct_letters} letters in the right spot")
print()

# ----------------------------------------------------------------------------
# 3. Dictionaries
# ----------------------------------------------------------------------------
print("3. Dictionaries")

# A dictionary stores key -> value pairs. You look values up by key,
# not by position.
letter_status = {"S": "absent", "T": "present"}
print("   T is", letter_status["T"])

letter_status["R"] = "correct"       # add a new key
letter_status["T"] = "correct"       # change an existing one
print("   now:", letter_status)

# Looking up a key that isn't there crashes with a KeyError.
# "in" checks first, and .get() gives a default instead of crashing.
print("   'Q' in letter_status:", "Q" in letter_status)
print("   letter_status.get('Q', 'unknown'):", letter_status.get("Q", "unknown"))

# Counting things is a very common use. .get(key, 0) + 1 handles the
# first time we see a key, when there's no count yet.
counts = {}
for letter in "LEVEL":
    counts[letter] = counts.get(letter, 0) + 1
print("   letter counts in LEVEL:", counts)

# Looping over a dictionary: .items() gives key and value together.
for letter, count in counts.items():
    print(f"   {letter} appears {count} time(s)")

# A dictionary can also be a lookup table, like Wordle's RANK.
RANK = {"absent": 1, "present": 2, "correct": 3}
print("   is correct better than present?", RANK["correct"] > RANK["present"])
print()

# ----------------------------------------------------------------------------
# 4. Sets
# ----------------------------------------------------------------------------
print("4. Sets")

# A set holds each value at most once, in no particular order.
letters = set("LEVEL")
print("   set('LEVEL'):", letters, "(order may vary)")

# The big reason to use a set: checking "x in my_set" is instant, however
# many items it holds. A list has to be checked one item at a time. With
# thousands of allowed Wordle words, that difference adds up.
allowed = {"CRANE", "SLATE", "TRAIN", "PRINT"}
print("   'PRINT' in allowed:", "PRINT" in allowed)
print("   'ZZZZZ' in allowed:", "ZZZZZ" in allowed)

allowed.add("LEMON")                 # add one item

# Combining sets:
#   a | b   union: in either        a & b   intersection: in both
#   a - b   difference: in a but not in b
a = set("PRINT")
b = set("TRAIN")
print("   letters in PRINT or TRAIN:", sorted(a | b))
print("   letters in both:", sorted(a & b))
print("   in PRINT but not TRAIN:", sorted(a - b))

# sorted() gives back a sorted LIST, handy for showing a set in order.
