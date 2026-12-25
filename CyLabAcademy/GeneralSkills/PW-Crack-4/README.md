# PW Crack 4

## Overview

This is a **General Skills** challenge from **Beginner picoMini 2022**, made by *LT 'syreal' Jones*.

Same idea as `PW Crack 3`, but the candidate list now has 100 passwords. Doing this by hand would be slow. A small script is the right tool.

## Goal

Automate the hash comparison over a bigger candidate list.

## Tools Used

| Tool | What it does |
| --- | --- |
| `python` + `hashlib` | Tests all 100 candidates with MD5. |

## Important Concepts

- **Brute force / dictionary attack:** trying every candidate until one matches.
- **Automation:** a computer checks thousands of candidates per second.
- **The hash stays the same:** you only need to find one input that produces it.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The PW Crack 4 challenge page](images/challenge-overview.png)

### Step 1: Get the list

The script contains:

```python
pos_pw_list = ["6288", "6152", "4c7a", ... , "49ec"]   # 100 entries
```

### Step 2: Test them all

```python
import ast, hashlib
script = open("level4.py").read()
candidates = ast.literal_eval(script.split("pos_pw_list = ")[1])
target = open("level4.hash.bin", "rb").read()
found = [c for c in candidates if hashlib.md5(c.encode()).digest() == target]
print(found)
```

Output:

```text
['507d']
```

### Step 3: Decrypt

```python
enc = open("level4.flag.txt.enc", "rb").read().decode()
print(str_xor(enc, "507d"))
```

## Result

```text
academy{fl45h_5pr1ng1ng_f8cf5d9c}
```

## What We Learned

- Automating a repeated check is faster and less error-prone than manual work.
- The size of the candidate list changes the time, not the method.
- Fast hashes like MD5 are not safe for passwords.
