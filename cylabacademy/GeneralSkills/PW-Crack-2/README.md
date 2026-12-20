# PW Crack 2

## Overview

This is an easy **General Skills** challenge from **Beginner picoMini 2022**, made by *LT 'syreal' Jones*.

It is the next step after `PW Crack 1`. The password is no longer written as plain text. It is built from character codes.

## Goal

Read the checker, rebuild the password, and decrypt the flag.

## Tools Used

| Tool | What it does |
| --- | --- |
| A text editor | Reads the checker. |
| `chr()` | Turns a number into its character. |

## Important Concepts

- **Character code:** every character has a number. For example, `chr(0x41)` is `A`.
- **Hex:** `0x33` is 51 in decimal.
- **Obfuscation is not encryption:** hiding a password in code does not protect it.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The PW Crack 2 challenge page](images/challenge-overview.png)

### Step 1: Read the comparison

```python
if( user_pw == chr(0x33) + chr(0x39) + chr(0x63) + chr(0x65) ):
```

### Step 2: Build the password

```python
password = chr(0x33) + chr(0x39) + chr(0x63) + chr(0x65)
print(password)   # 39ce
```

So the password is `39ce`.

### Step 3: Decrypt

```python
enc = open("level2.flag.txt.enc", "rb").read().decode()
print(str_xor(enc, "39ce"))
```

## Result

```text
academy{tr45h_51ng1ng_82234aa4}
```

## What We Learned

- `chr()` and `ord()` convert between characters and numbers.
- Hex codes are just another way to write a number.
- Renaming or splitting a secret does not make it safer.
