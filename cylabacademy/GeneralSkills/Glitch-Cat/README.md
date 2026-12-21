# Glitch Cat

## Overview

This is an easy **General Skills** challenge from **Beginner picoMini 2022**, made by *LT 'syreal' Jones*.

The flag printing service is "glitching". When you connect, it does not print the flag. It prints a **Python expression** that builds the flag:

```text
'academy{gl17ch_m3_n07_' + chr(0x63) + chr(0x62) + ... + '}'
```

## Goal

Evaluate the expression and recover the real flag.

## Tools Used

| Tool | What it does |
| --- | --- |
| `nc` | Connects to the service. |
| `python` | Evaluates the expression. |

## Important Concepts

- **String concatenation:** `"a" + "b"` makes `"ab"`.
- **`chr(n)`:** returns the character for a number. `chr(0x63)` is `c`.
- **Hex:** `0x63` is 99 in decimal.
- **Never `eval()` untrusted input blindly:** here you can see the whole expression and it is only literals and `chr()` calls.

## Step-by-Step Explanation

![The Glitch Cat challenge page](images/challenge-overview.png)

### Step 1: Connect

```bash
nc xebec.cylabacademy.net <port>
```

Output:

```text
'academy{gl17ch_m3_n07_' + chr(0x63) + chr(0x62) + chr(0x63) + chr(0x31) + chr(0x38) + chr(0x61) + chr(0x32) + chr(0x34) + '}'
```

### Step 2: Decode the character codes

| code | 0x63 | 0x62 | 0x63 | 0x31 | 0x38 | 0x61 | 0x32 | 0x34 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| char | c | b | c | 1 | 8 | a | 2 | 4 |

### Step 3: Join everything

```python
print('academy{gl17ch_m3_n07_' + chr(0x63) + chr(0x62) + chr(0x63) + chr(0x31)
      + chr(0x38) + chr(0x61) + chr(0x32) + chr(0x34) + '}')
```

## Result

```text
academy{gl17ch_m3_n07_cbc18a24}
```

## What We Learned

- A "glitch" may just be a different representation of the same data.
- `chr()` converts numbers to characters.
- Read an expression before evaluating it, and never evaluate data you do not understand.
