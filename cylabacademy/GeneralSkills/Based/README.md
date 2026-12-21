# Based

## Overview

This is a **General Skills** challenge from **picoCTF 2019**, made by *Alex Fulton and Daniel Tunitis*.

A server asks you to convert values between number systems and between text and bytes. It uses several bases: binary (base 2), octal (base 8), decimal (base 10) and hexadecimal (base 16). Each answer is checked, and a wrong answer ends the game.

## Goal

Practice converting numbers and text between bases, and automate the answers.

## Tools Used

| Tool | What it does |
| --- | --- |
| `nc` | Connects to the service. |
| `python` | Converts values with `bin()`, `oct()`, `hex()`, `int()` and `chr()`. |

## Important Concepts

- **Base:** how many digits a number system uses. Binary uses 2, octal 8, decimal 10, hex 16.
- **Byte:** one character is one byte (0-255).
- **`int(text, base)`:** reads a number in a given base.
- **`chr(number)`:** turns a byte value into a character.
- **`bytes.fromhex("7375")`:** turns hex digits into bytes.

Useful examples:

```text
binary   01110000 -> 112 -> 'p'
octal    143      ->  99 -> 'c'
decimal  156      -> 156 -> 'œ'   (not a letter here)
hex      6368     -> 'ch'
```

## Step-by-Step Explanation

![The Based challenge page](images/challenge-overview.png)

### Step 1: Connect

```bash
nc xebec.cylabacademy.net <port>
```

### Step 2: See the question types

The service gives questions like:

```text
Please give the 01110000 01101001 01100101 as a word.
Please give me the  143 157 155 160 165 164 145 162 as a word.
Please give me the 6368616972 as a word.
```

### Step 3: Decode each type

- Space-separated groups of eight 0/1 digits: binary bytes.
- Space-separated 3-digit numbers: octal bytes.
- One long hex string: pairs of hex digits.

```python
def to_word(value):
    tokens = value.split()
    if len(tokens) == 1 and set(tokens[0]) <= set("01") and len(tokens[0]) % 8 == 0:
        bits = tokens[0]
        return "".join(chr(int(bits[i:i+8], 2)) for i in range(0, len(bits), 8))
    if len(tokens) == 1 and len(tokens[0]) % 2 == 0:
        return bytes.fromhex(tokens[0]).decode("latin-1")
    if all(len(t) == 8 and set(t) <= set("01") for t in tokens):
        return "".join(chr(int(t, 2)) for t in tokens)
    if all(len(t) == 3 and t[0] in "123" for t in tokens):
        return "".join(chr(int(t, 8)) for t in tokens)
    return "".join(chr(int(t)) for t in tokens)
```

### Step 4: Automate and collect the flag

A loop reads the question, computes the answer, and sends it:

```text
You've beaten the challenge
Flag: academy{learning_about_converting_values_b1fae0eb}
```

## Result

```text
academy{learning_about_converting_values_b1fae0eb}
```

## What We Learned

- The same bytes can be written in many bases.
- `int(x, base)`, `bin`, `oct`, `hex`, `chr` and `bytes.fromhex` cover almost every conversion.
- A wrong guess can end an interactive challenge, so test your decoder carefully.
