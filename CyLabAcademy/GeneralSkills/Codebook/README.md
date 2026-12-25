# Codebook

## Overview

This is an easy **General Skills** challenge from **Beginner picoMini 2022**, made by *LT 'syreal' Jones*.

You get two files: `code.py` and `codebook.txt`. The script builds a password from single characters of the codebook, then XORs an encrypted flag with that password.

## Goal

Understand the index expression, rebuild the password, and recover the flag.

## Tools Used

| Tool | What it does |
| --- | --- |
| A text editor | Reads both files. |
| Indexing `text[i]` | Python syntax for "the character at position i". |

## Important Concepts

- **String indexing:** positions start at 0. `text[0]` is the first character.
- **XOR:** the same reversible operation as in the other picoMini challenges.
- **Reading a formula:** the password is a list of indices into the codebook.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The Codebook challenge page](images/challenge-overview.png)

### Step 1: Read the codebook

```text
azbycxdwevfugthsirjqkplomn
```

Number the characters from 0:

| index | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| char | a | z | b | y | c | x | d | w | e | v | f | u | g | t | h | s | i | r | j | q | k | p | l | o | m | n |

### Step 2: Rebuild the password

```python
password = codebook[4] + codebook[14] + codebook[13] + codebook[14] + \
           codebook[23] + codebook[25] + codebook[16] + codebook[0] + codebook[25]
```

That is:

```text
c + h + t + h + o + n + i + a + n  =  "chthonian"
```

"Chthonian" means "of the underworld". It is a fitting password for a serpent challenge.

### Step 3: Decrypt

```python
flag = str_xor(flag_enc, "chthonian")
```

## Result

```text
academy{c0d3b00k_455157_4b76fd7e}
```

## What We Learned

- Index positions start at 0, not 1.
- A short formula can hide a full password.
- Writing the table out by hand is a good way to avoid mistakes.
