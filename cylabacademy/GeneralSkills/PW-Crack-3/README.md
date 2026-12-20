# PW Crack 3

## Overview

This is a **General Skills** challenge from **Beginner picoMini 2022**, made by *LT 'syreal' Jones*.

You get a password checker (`level3.py`), an encrypted flag (`level3.flag.txt.enc`), and a hash file (`level3.hash.bin`). The checker hashes your password with MD5 and compares it with the stored hash. The script also gives you a short list of 7 possible passwords.

## Goal

Learn how a password hash works, and why a small candidate list makes cracking easy.

## Tools Used

| Tool | What it does |
| --- | --- |
| A text editor | Reads the checker and the candidate list. |
| `python` + `hashlib` | Computes MD5 hashes and compares them. |

## Important Concepts

- **Hash:** a one-way fingerprint of data. `MD5("ec27")` is always the same 16 bytes, but you cannot turn the hash back into the password.
- **Candidate list:** the challenge gives 7 possible passwords. You only need to test them.
- **Why hashing is weak here:** a short, human-made password can be guessed. A dictionary attack tries a list of candidates.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The PW Crack 3 challenge page](images/challenge-overview.png)

### Step 1: Read the checker

```python
correct_pw_hash = open('level3.hash.bin', 'rb').read()
...
m = hashlib.md5()
m.update(user_pw.encode())
if m.digest() == correct_pw_hash:
    decryption = str_xor(flag_enc.decode(), user_pw)
```

### Step 2: Test the 7 candidates

```python
import hashlib
target = open("level3.hash.bin", "rb").read()
candidates = ["6997", "3ac8", "f0ac", "4b17", "ec27", "4e66", "865e"]
for c in candidates:
    if hashlib.md5(c.encode()).digest() == target:
        print("password:", c)
```

Output:

```text
password: ec27
```

### Step 3: Decrypt the flag

The flag file is XORed with the password, exactly like `PW Crack 1`:

```python
enc = open("level3.flag.txt.enc", "rb").read().decode()
print(str_xor(enc, "ec27"))
```

## Result

```text
academy{m45h_fl1ng1ng_b8034615}
```

## What We Learned

- A hash cannot be reversed, but it can be compared with hashes of guesses.
- Short passwords from a small list are easy to crack.
- MD5 is fast, which makes it a poor choice for storing passwords.
