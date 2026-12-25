# Lets Warm Up

## Overview

This is an easy **General Skills** challenge from **picoCTF 2019**, made by *Sanjay C and Danny Tunitis*.

The question is: if a word starts with `0x70` in hexadecimal, what does it start with in ASCII?

## Goal

Practice converting a hex value to an ASCII character.

## Tools Used

| Tool | What it does |
| --- | --- |
| ASCII table, or `python` | Finds the character. |

## Important Concepts

- **ASCII:** a table that maps numbers to characters.
- **`0x70`:** hexadecimal for 112.

## Step-by-Step Explanation

![The Lets Warm Up challenge page](images/challenge-overview.png)

### Convert

```text
0x70 = 7 * 16 + 0 = 112
```

Look up ASCII code 112:

```python
print(chr(112))  # p
```

```text
112 -> 'p'
```

So the word starts with the letter `p` (for example, "pico").

## Result

```text
academy{p}
```

The flag was checked on the platform.

## What We Learned

- Hex `0x70` is decimal 112.
- `chr()` converts a number to its character.
- ASCII is the bridge between numbers and text.
