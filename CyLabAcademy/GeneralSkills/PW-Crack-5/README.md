# PW Crack 5

## Overview

This is a **General Skills** challenge from **Beginner picoMini 2022**, made by *LT 'syreal' Jones*.

The candidate list is now a real dictionary file with many words. The checker compares MD5 hashes, so the method is the same as in `PW Crack 3` and `4`, but the list is much bigger.

## Goal

Use a dictionary attack with a loop that stops at the first match.

## Tools Used

| Tool | What it does |
| --- | --- |
| `python` + `hashlib` | Hashes each dictionary word and compares it. |

## Important Concepts

- **Dictionary attack:** trying every word in a list.
- **Early exit:** stop as soon as the password is found.
- **Performance:** hashing thousands of words is still very fast.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The PW Crack 5 challenge page](images/challenge-overview.png)

### Step 1: Read the checker

```python
target = open("level5.hash.bin", "rb").read()
for word in open("dictionary.txt"):
    word = word.strip()
    if hashlib.md5(word.encode()).digest() == target:
        print(word)
        break
```

### Step 2: Run the loop

```text
eee0
```

### Step 3: Decrypt

```python
enc = open("level5.flag.txt.enc", "rb").read().decode()
print(str_xor(enc, "eee0"))
```

## Result

```text
academy{h45h_sl1ng1ng_27d64792}
```

## What We Learned

- The dictionary attack is the same idea as before, just with more guesses.
- Good passwords must not come from a dictionary.
- A short script can test thousands of candidates in a moment.
