# fixme2.py

## Overview

This is an easy **General Skills** challenge from **Beginner picoMini 2022**, made by *LT 'syreal' Jones*.

Like `fixme1.py`, this is a small Python script with a syntax error. The error is in a single comparison.

## Goal

Fix the error and recover the flag.

## Tools Used

| Tool | What it does |
| --- | --- |
| A text editor | Reads and changes the script. |
| `python` | Checks the fixed logic. |

## Important Concepts

- **Assignment (`=`) vs comparison (`==`):** `x = 1` stores a value; `x == 1` asks a question.
- **`if` condition:** the expression after `if` must be a value, not an assignment.
- **XOR:** the same simple hiding operation as in `fixme1.py`.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The fixme2.py challenge page](images/challenge-overview.png)

### Step 1: Read the script

The broken part is:

```python
if flag = "":
  print('String XOR encountered a problem, quitting.')
else:
  print('That is correct! Here\'s your flag: ' + flag)
```

### Step 2: Find the error

`flag = ""` assigns an empty string. Python 3 does not allow an assignment inside an `if`. You need a comparison.

### Step 3: Fix it

```python
if flag == "":
```

### Step 4: Recover the flag

Copy the `str_xor` function and the encrypted bytes into your own script (see `fixme1.py` for the same pattern), or fix the file and run it in a safe environment. The XOR key is again `enkidu`.

## Result

```text
academy{3qu4l1ty_n0t_4551gnm3nt_341eebbc}
```

## What We Learned

- `=` and `==` are different. One stores, one compares.
- Error messages point to the line, but you still need to understand the code.
- Small scripts are easy to read and reproduce by hand.
