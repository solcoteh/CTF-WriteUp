# 2warm

## Overview

This is an easy **General Skills** challenge from **picoCTF 2019**, made by *Sanjay C and Danny Tunitis*.

There is no file to download. The challenge asks one question: can you convert the number 42 from base 10 (decimal) to base 2 (binary)?

## Goal

Practice a decimal-to-binary conversion.

## Tools Used

| Tool | What it does |
| --- | --- |
| Paper, or `python` | Does the conversion. |

## Important Concepts

- **Base 10:** digits 0-9. Each place is a power of 10.
- **Base 2:** digits 0 and 1. Each place is a power of 2: 1, 2, 4, 8, 16, 32, ...

## Step-by-Step Explanation

![The 2warm challenge page](images/challenge-overview.png)

### Method 1: divide by 2

```text
42 / 2 = 21  remainder 0
21 / 2 = 10  remainder 1
10 / 2 =  5  remainder 0
 5 / 2 =  2  remainder 1
 2 / 2 =  1  remainder 0
 1 / 2 =  0  remainder 1
```

Read the remainders from bottom to top: `101010`.

### Method 2: add powers of 2

```text
42 = 32 + 8 + 2
   = 2^5 + 2^3 + 2^1
   = 1 0 1 0 1 0
```

### Method 3: Python

```python
print(bin(42))     # 0b101010
print(bin(42)[2:]) # 101010
```

## Result

```text
academy{101010}
```

The flag was checked on the platform.

## What We Learned

- Binary is another way to write the same number.
- Dividing by 2 and reading the remainders is a reliable method.
- `bin()` does the work in one line.
