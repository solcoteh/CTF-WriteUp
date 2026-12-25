# ASCII Numbers

## Overview

This is an easy **General Skills** challenge made by *LT 'syreal' Jones*.

The challenge gives a long line of hexadecimal numbers. Each number is the code of one character. There is no file to download.

## Goal

Convert the numbers into readable text.

## Tools Used

| Tool | What it does |
| --- | --- |
| `python` | Converts the numbers and joins the characters. |
| `xxd -r` | Optional: turns a hex dump into bytes. |

## Important Concepts

- **ASCII / byte code:** a number from 0 to 255 that represents a character.
- **Hexadecimal:** base 16. `0x61` is 97 in decimal, which is the letter `a`.
- **Decoding:** turning numbers back into text.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The ASCII Numbers challenge page](images/challenge-overview.png)

### Step 1: Copy the numbers

```text
0x61 0x63 0x61 0x64 0x65 0x6d 0x79 0x7b 0x34 0x35 0x63 0x31 0x31 0x5f 0x6e 0x30 0x5f 0x71 0x75 0x33 0x35 0x37 0x31 0x30 0x6e 0x35 0x5f 0x31 0x6c 0x6c 0x5f 0x74 0x33 0x31 0x31 0x5f 0x79 0x33 0x5f 0x6e 0x30 0x5f 0x6c 0x31 0x33 0x35 0x5f 0x65 0x39 0x36 0x63 0x38 0x63 0x61 0x38 0x7d
```

### Step 2: Convert with Python

```python
numbers = "0x61 0x63 0x61 ... 0x7d".split()
print("".join(chr(int(n, 16)) for n in numbers))
```

What this does:

- `split()` makes a list of the tokens.
- `int(n, 16)` reads each token as a hexadecimal number.
- `chr(...)` turns the number into a character.
- `"".join(...)` joins the characters into one string.

## Result

```text
academy{45c11_n0_qu35710n5_1ll_t311_y3_n0_l135_e96c8ca8}
```

## What We Learned

- Hex is a common way to show bytes.
- Decoding is usually a short loop: read a number, convert it, join the result.
- The flag shape (`academy{...}`) is a useful check that the decoding is correct.
