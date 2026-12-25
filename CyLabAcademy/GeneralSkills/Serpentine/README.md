# Serpentine

## Overview

This is a **General Skills** challenge from **Beginner picoMini 2022**, made by *LT 'syreal' Jones*.

You get a Python script with a menu:

- `a` prints an encouragement message,
- `b` says "Oops! I must have misplaced the print_flag function!",
- `c` quits.

The flag-printing function exists in the file, but the menu never calls it.

## Goal

Find the flag in the source code.

## Tools Used

| Tool | What it does |
| --- | --- |
| A text editor | Reads the script. |
| `python` | Recomputes the XOR. |

## Important Concepts

- **Dead code:** a function that exists but is never called.
- **XOR:** the hiding operation used by `str_xor(secret, key)`.
- **Reading code before running it:** the script is short, so the logic is easy to check by eye.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The Serpentine challenge page](images/challenge-overview.png)

### Step 1: Read the script

Near the top:

```python
def print_flag():
  flag = str_xor(flag_enc, 'enkidu')
  print(flag)
```

But the menu only has:

```python
elif choice == 'b':
  print('\nOops! I must have misplaced the print_flag function! Check my source code!\n\n')
```

So option `b` never calls `print_flag`.

### Step 2: Use the function yourself

Copy `str_xor` and `flag_enc` into your own script, then call:

```python
print(str_xor(flag_enc, 'enkidu'))
```

## Result

```text
academy{7h3_r04d_l355_7r4v3l3d_a53ad185}
```

## What We Learned

- The source code is often more honest than the program's menu.
- Look for functions that are defined but never called.
- You do not always need to run the original program to solve the challenge.
