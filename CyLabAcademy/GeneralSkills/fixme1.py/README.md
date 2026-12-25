# fixme1.py

## Overview

This is an easy **General Skills** challenge from **Beginner picoMini 2022**, made by *LT 'syreal' Jones*.

You get a short Python script with a syntax error. The script is almost ready: it builds the flag from an encrypted string, but one line stops Python from running it.

## Goal

Find and fix the syntax error, then recover the flag.

## Tools Used

| Tool | What it does |
| --- | --- |
| A text editor | Reads and changes the script. |
| `python` | Checks the code and runs the fixed logic. |

## Important Concepts

- **Syntax error:** a grammar mistake. Python cannot even start the program.
- **Indentation:** the spaces at the start of a line. In Python, indentation is part of the language.
- **XOR:** a simple bit operation used here to hide the flag. `str_xor` XORs each character of the secret with a repeating key.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The fixme1.py challenge page](images/challenge-overview.png)

### Step 1: Download and read the script

Click the link on the challenge page. The script is named `fixme1.py`.

The important part:

```python
flag = str_xor(flag_enc, 'enkidu')
  print('That is correct! Here\'s your flag: ' + flag)
```

### Step 2: Find the error

The `print` line has two extra spaces at the start. It is not inside a block, so Python reports an indentation error.

### Step 3: Fix it

```python
flag = str_xor(flag_enc, 'enkidu')
print('That is correct! Here\'s your flag: ' + flag)
```

### Step 4: Recover the flag

Instead of running someone else's script, you can copy the `str_xor` function and the encrypted bytes into your own small script:

```python
def str_xor(secret, key):
    new_key = key
    i = 0
    while len(new_key) < len(secret):
        new_key += key[i]
        i = (i + 1) % len(key)
    return "".join(chr(ord(s) ^ ord(k)) for s, k in zip(secret, new_key))

flag_enc = chr(0x04) + chr(0x0d) + chr(0x0a) + chr(0x0d) + chr(0x01) + chr(0x18) + chr(0x1c) + chr(0x15) + chr(0x5a) + chr(0x07) + chr(0x00) + chr(0x46) + chr(0x0b) + chr(0x1a) + chr(0x5a) + chr(0x1d) + chr(0x1d) + chr(0x2a) + chr(0x06) + chr(0x1c) + chr(0x5a) + chr(0x5c) + chr(0x55) + chr(0x40) + chr(0x3a) + chr(0x08) + chr(0x5d) + chr(0x5a) + chr(0x53) + chr(0x40) + chr(0x52) + chr(0x0f) + chr(0x0f) + chr(0x14)
print(str_xor(flag_enc, 'enkidu'))
```

## Result

```text
academy{1nd3nt1ty_cr1515_f63757ad}
```

## What We Learned

- A syntax error stops the program before any logic runs.
- Python indentation is meaningful: an extra space can break a line.
- You can understand and reproduce a small script without executing it.
