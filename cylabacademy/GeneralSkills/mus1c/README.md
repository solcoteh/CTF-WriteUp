# mus1c

## Overview

This is a **Medium General Skills** challenge from **picoCTF 2019**, made by *Danny*.

The handout is a text file that looks like song lyrics. It is really a program in **Rockstar**, an esoteric programming language where programs look like rock lyrics.

Rockstar uses poetic numbers: the number of letters in words becomes digits. `shout X` prints X. The program prints a list of numbers, and those numbers are ASCII codes for the flag text.

## Goal

Run or interpret the Rockstar program and convert its output to text.

## Tools Used

| Tool | What it does |
| --- | --- |
| A Rockstar interpreter | Executes the lyrics as a program. |
| `python` | Converts the numbers with `chr()`. |

## Important Concepts

- **Esoteric language:** a programming language made for fun or art.
- **Poetic literal:** a number written as words, for example "a CTFFFFFFF" (1 followed by 9).
- **ASCII:** each printed number is a character code.

## Step-by-Step Explanation

![The mus1c challenge page](images/challenge-overview.png)

### What was tried

1. The `rockstar` package on PyPI: it is a joke package, not an interpreter.
2. `rockstar-py` (a transpiler): it generated Python with untranslated lines such as `put This into my_flag`, so it could not run.
3. `oleobal/rockstar-interpreter` (Python): it crashed with an `IndexError` on this program.
4. `wolfgang42/rockstar-js` (JavaScript): its parser rejected a line with an apostrophe.
5. `chirp` (C): it needs `flex` and `bison`, which are not installed here.

The lyrics were read by hand. They use `Pico`, `This`, `my song`, `my lyric`, `shout`, `knock down` (subtract) and `build up` (add).

## Status

**Not solved.** No flag was recovered. No working Rockstar interpreter was available in this environment.

## What We Learned

- Esoteric languages are real languages with a grammar.
- A "lyrics" file can be executable logic.
- Always read the code before running it, even when it looks like a poem.

## Notes for the Next Attempt

- Build an interpreter (chirp) where `flex` and `bison` are installed.
- Or write a small interpreter for the subset of Rockstar used here.
