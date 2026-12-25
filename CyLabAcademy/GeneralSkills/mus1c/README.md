# mus1c

## Overview

- **Category:** General Skills
- **Difficulty:** Medium
- **Event:** picoCTF 2019
- **Author:** Danny

## Description

> I wrote you a song. Put it in the academy{} flag format.

File: [attachments/lyrics.txt](attachments/lyrics.txt)

## Solution

The lyrics are a program in the **Rockstar** esoteric programming language.

Key Rockstar rules used here:
- `X is ...` sets a variable to a poetic number (word lengths become digits).
- `Put X into Y` assigns a value.
- `Knock X down` subtracts 1 (repeated `down` subtracts more).
- `Build X up` adds 1.
- `Shout X` prints the numeric value.

Interpreting the program (or running it in a Rockstar interpreter) gives this output:

```text
114
114
114
111
99
107
110
114
110
48
49
49
51
114
```

Convert the numbers to ASCII characters:

```python
nums = [114,114,114,111,99,107,110,114,110,48,49,49,51,114]
print(''.join(chr(n) for n in nums))
```

Output:

```text
rrrocknrn0113r
```

## Flag

```text
academy{rrrocknrn0113r}
```

## What We Learned

- Rockstar programs look like song lyrics but execute as code.
- "Poetic literals" encode numbers using word lengths.
- Converting decimal output to ASCII is a common final step.
