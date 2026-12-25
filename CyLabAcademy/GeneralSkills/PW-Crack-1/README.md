# PW Crack 1

## Overview

This is an easy **General Skills** challenge from **Beginner picoMini 2022**, made by *LT 'syreal' Jones*.

You get a password checker (`level1.py`) and an encrypted flag (`level1.flag.txt.enc`). The checker asks for a password. If the password is right, it decrypts the flag.

## Goal

Read the checker, find the password, and decrypt the flag.

## Tools Used

| Tool | What it does |
| --- | --- |
| A text editor | Reads the Python checker. |
| `python` | Repeats the XOR decryption. |

## Important Concepts

- **Hard-coded password:** a password written directly in the code. Anyone who reads the code can see it.
- **XOR decryption:** `str_xor(secret, key)` with the same key encrypts and decrypts.
- **Encrypted flag file:** the `.enc` file is not readable until it is XORed with the password.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The PW Crack 1 challenge page](images/challenge-overview.png)

### Step 1: Read the checker

```python
def level_1_pw_check():
    user_pw = input("Please enter correct password for flag: ")
    if( user_pw == "8713"):
        print("Welcome back... your flag, user:")
        decryption = str_xor(flag_enc.decode(), user_pw)
        print(decryption)
```

The password is `8713`. It is written in plain sight.

### Step 2: Decrypt

```python
def str_xor(secret, key):
    new_key = key
    i = 0
    while len(new_key) < len(secret):
        new_key += key[i]
        i = (i + 1) % len(key)
    return "".join(chr(ord(s) ^ ord(k)) for s, k in zip(secret, new_key))

enc = open("level1.flag.txt.enc", "rb").read().decode()
print(str_xor(enc, "8713"))
```

## Result

```text
academy{545h_r1ng1ng_d218163c}
```

## What We Learned

- A password stored in client-side code is not secret.
- XOR with a repeating key is easy to reverse once the key is known.
- Reading the code is often enough; you do not need to guess.
