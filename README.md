![Python Primer: Let's build Wordle](banner.png)

# C&P Primers: Python, Building Wordle

In this primer, students build a working terminal version of Wordle in Python, one piece at a time. Each step adds a single new idea to a program that already works. By the end, they've used strings, functions, loops, dictionaries, sets, files and random choices, each for a real reason, and they have a game they can play and share.

## What's in the folder

```
python-primer-wordle/
├── README.md                        ← this file
├── LICENSE
├── session/                         ← what we build together, live
│   ├── step01_one_guess.py          a secret word and a single guess
│   ├── step02_letter_by_letter.py   correct / present / absent (simple rules)
│   ├── step03_real_scoring.py       the real rules for repeated letters
│   ├── step04_six_guesses.py        the game loop: six guesses, win or lose
│   ├── step05_valid_guesses.py      only accept real five-letter words
│   ├── step06_colour.py             green, yellow and grey tiles
│   ├── step07_keyboard.py           an on-screen keyboard of used letters
│   ├── step08_wordle.py             the finished game
│   ├── answers.txt                  450 words the game can pick as the answer
│   └── allowed.txt                  575 more words players may guess
└── reference/                       ← for students to read on their own
    ├── ref01_basics_and_io.py       variables, types, print, f-strings, string methods, input
    ├── ref02_control_flow.py        if/elif/else, and/or/not, loops, break/continue, for-else
    ├── ref03_functions.py           parameters, return, defaults, scope, __name__
    ├── ref04_lists_dicts_sets.py    lists, tuples, dictionaries, sets
    └── ref05_files_random_colour.py files, pathlib, try/except, random, ANSI colour
```

**Session files** are complete programs. Each one runs on its own, and each is the previous step plus one new idea. New code is marked with `---- NEW IN STEP N ----` or `CHANGED IN STEP N` comments, so students can see exactly what changed, and anyone who falls behind can jump in by opening the next file.

**Reference files** are not taught during the session. They cover the Python basics the build relies on, so the session can stay focused on the game. Point students to them when a question is about syntax rather than the game ("why does `int(input())` crash when I type a word?" → ref05, section 3). Each one runs, and a few sections ask for input so students can try things.

## How to run

Any Python 3.8 or newer works, and nothing needs to be installed.

```
python step01_one_guess.py
```

On macOS and Linux, use `python3` if `python` isn't found. Steps 1 to 7 are single files. Step 8 also needs `answers.txt` and `allowed.txt` in the same folder, and it finds them there no matter which folder it's run from.

**Colour (steps 6 to 8).** The coloured tiles use ANSI escape codes. They work in Terminal on macOS, Windows Terminal, PowerShell, VS Code, PyCharm and Thonny. **IDLE's output window doesn't support them**, and shows text like `[30;42m` instead. Students using IDLE can either run the file from a terminal or set `USE_COLOUR = False` near the top of the file, which switches to the bracket style from steps 2 to 5.

## Running the session

The steps fit a 90-minute session. If time is short, steps 7 and 8 work well as take-home extensions, because step 6 already looks and plays like Wordle.

| Step | Time | The game gains... | The Python idea that makes it possible |
|---|---|---|---|
| 1 | 8 min | a secret word and a guess | variables, constants, `input()`, `.strip().upper()`, `==`, f-strings |
| 2 | 12 min | a clue for every letter | `def` and `return`, lists and `.append()`, `for` with `zip()`, `in` |
| 3 | 15 min | correct clues for repeated letters | dictionaries, `.get(key, 0)`, `range()` and indexes, two-pass algorithms |
| 4 | 12 min | six guesses, winning and losing | the game loop, `break`, `for ... else`, a list of tuples |
| 5 | 10 min | protection from bad guesses | `while True` validation, `continue`, `.isalpha()`, sets |
| 6 | 10 min | coloured tiles | escape codes, a dictionary as a lookup table, `print(end="")` |
| 7 | 13 min | a keyboard of used letters | a dictionary that grows, ranking with another dictionary, nested loops |
| 8 | 10 min | a different word every game | files and `with open`, `pathlib`, `try/except`, `random.choice`, `__main__` |

### Points to slow down on

- **Step 1: clean input once, at the door.** `.strip().upper()` runs as soon as the guess is read, so nothing else in the program ever worries about "print" vs " PRINT ". It's the same idea as validation in step 5: deal with messy input in one place.
- **Step 2 ends on a bug, on purpose.** Have students type TOTAL. The simple rules mark both T's as present, which tells the player PRINT has two T's. Let them find it before you explain it.
- **Step 3 is the heart of the primer.** Each letter of the secret word can "pay out" only once. Work TOTAL against PRINT on the board by hand, then a harder one: guess LEVEL against HELLO gives present, correct, absent, absent, present. The second pass with `unused` counts is a small, real algorithm, and it's an easy bug to miss: plenty of quick Wordle clones get repeated letters wrong.
- **Step 4: `for ... else`.** Most students have never seen it. The `else` runs only if the loop wasn't broken out of, which is exactly "used all six guesses without winning". The step ends by showing that PRINTER crashes the program, which sets up step 5.
- **Step 5: sets vs lists.** `"PRINT" in ALLOWED_WORDS` is instant for a set but checks every item in a list. With 100 words nobody would notice, but the real game has thousands, and the habit matters.
- **Step 7: colours only move up.** A letter that has been green must never go back to yellow because a later guess has it in the wrong spot. The `RANK` dictionary turns "better news" into a number comparison. It's also the first time a function changes a dictionary the caller passed in, rather than returning a new one.
- **Step 8: why `Path(__file__).parent`.** `open("answers.txt")` looks in whatever folder the command was run from, not where the script lives. This causes the most common "it works on my machine" error students will ever see. Run step 8 from a different folder to show that it still works.

### A note on the fixed word

Steps 1 to 7 always use PRINT as the secret word, so every demonstration is predictable. A good demonstration game is SLATE (one yellow T), then TRAIN (green R, yellow T, I, N), then PRINT. Step 8 picks a random word from `answers.txt` every game.

## The word lists

`answers.txt` holds 450 common words, including plenty of programming words such as INPUT, PRINT, ARRAY, QUERY, DEBUG, TOKEN and LOGIC. `allowed.txt` holds 575 more words that players may guess but that will never be the answer, such as the popular opening guesses ADIEU, IRATE and STARE. Every answer is also an allowed guess.

The guess list is deliberately modest, so a player will occasionally have a real word rejected. Both files are plain text with one word per line, and lines starting with `#` are ignored. Students can add words to either file without touching the code. Swapping in a full dictionary is the first stretch goal.

## Stretch goals for students

These are listed roughly from easiest to hardest.

1. **A bigger dictionary.** Find a public list of five-letter English words and use it as `allowed.txt`. Then check how long `in` takes with the words in a list compared with a set, using the `time` module.
2. **No repeated guesses.** Refuse a word the player has already tried, without using up a turn.
3. **Hard mode.** Any letter shown green must stay in the same spot in later guesses, and any yellow letter must be used again.
4. **A shareable result.** After a game, print the grid as coloured squares with no letters, like the real game's share text.
5. **Saved statistics.** Keep games played, wins and the guess distribution in a file (`json` makes this easy), so the stats survive between runs.
6. **A daily word.** Use today's date with `datetime` to pick the same answer for everyone each day.
7. **A solver.** Write a function that, given the guesses and clues so far, lists every answer that is still possible. Then make it suggest the guess that narrows the list down the most. This is a real puzzle.
