# convertme.py

## Overview

This is an easy **General Skills** challenge from **Beginner picoMini 2022**, made by *LT 'syreal' Jones*.

The script picks a random number and asks you to write it in **binary**. If your answer is correct, it prints the flag.

## Goal

Practice converting a number from decimal (base 10) to binary (base 2).

## Tools Used

| Tool | What it does |
| --- | --- |
| `python` | Runs the conversion logic. |
| `bin()` | Python's built-in decimal-to-binary helper. |

## Important Concepts

- **Base 10 (decimal):** the normal number system. It uses digits 0-9.
- **Base 2 (binary):** a number system with only 0 and 1. Each place is a power of 2.
- **Converting:** divide the number by 2 again and again. The remainders, read from bottom to top, are the binary digits.

Example: 21 in binary

```text
21 / 2 = 10  remainder 1
10 / 2 =  5  remainder 0
 5 / 2 =  2  remainder 1
 2 / 2 =  1  remainder 0
 1 / 2 =  0  remainder 1
```

Read the remainders from bottom to top: `10101`.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The convertme.py challenge page](images/challenge-overview.png)

### Step 1: Read the script

The script asks:

```text
If <num> is in decimal base, what is it in binary base?
Answer:
```

It then checks `int(ans, base=2) == num`.

### Step 2: Compute the answer

```python
num = 21
answer = bin(num)[2:]
print(answer)
```

`bin(21)` returns `'0b10101'`. Slicing `[2:]` removes the `0b` prefix.

### Step 3: Why the flag is fixed

The random number changes every run, but the flag does not depend on it. After a correct answer, the script prints `str_xor(flag_enc, 'enkidu')`.

## Result

```text
academy{4ll_y0ur_b4535_fff0af3d}
```

## What We Learned

- Binary is just another way to write a number.
- `bin()` and repeated division by 2 are two ways to convert.
- A program's random input does not always affect the secret output.
