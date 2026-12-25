# Warmed Up

## Overview

This is an easy **General Skills** challenge from **picoCTF 2019**, made by *Sanjay C and Danny Tunitis*.

The question is: what is `0x3D` (base 16) in decimal (base 10)?

## Goal

Practice hexadecimal-to-decimal conversion.

## Tools Used

| Tool | What it does |
| --- | --- |
| Paper, or `python` | Does the conversion. |

## Important Concepts

- **Hexadecimal:** base 16. Digits are 0-9 and a-f (a = 10, ..., f = 15).
- **Place values:** each hex digit is a power of 16 (1, 16, 256, ...).

## Step-by-Step Explanation

![The Warmed Up challenge page](images/challenge-overview.png)

### By hand

```text
0x3D = 3 * 16 + 13
     = 48 + 13
     = 61
```

`D` is 13 in decimal.

### With Python

```python
print(int("3D", 16))  # 61
```

## Result

```text
academy{61}
```

The flag was checked on the platform.

## What We Learned

- Hex digits above 9 use letters: `A`=10 ... `F`=15.
- Converting to decimal means multiplying each digit by its place value and adding.
