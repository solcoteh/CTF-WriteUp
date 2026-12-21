# binhexa

## Overview

This is an easy **General Skills** challenge from **picoCTF 2024**, made by *Nana Ama Atombo-Sackey*.

A server gives you two binary numbers and six operations, one per question: `&`, `|`, `^`, `+`, `*`, `>>`, `<<` (and similar). You must send each result as binary. At the end you send the last result in hexadecimal and receive the flag.

A wrong answer is not fatal: the server says "Incorrect. Try again".

## Goal

Practice bitwise and arithmetic operations on binary numbers.

## Tools Used

| Tool | What it does |
| --- | --- |
| `nc` | Connects to the service. |
| `python` | Computes the answers. |

## Important Concepts

- **Binary number:** written with 0 and 1.
- **Bitwise AND (`&`):** a bit is 1 only if both bits are 1.
- **Bitwise OR (`|`):** a bit is 1 if at least one bit is 1.
- **Bitwise XOR (`^`):** a bit is 1 if the bits are different.
- **Shift (`>>`, `<<`):** moves bits right (divide by 2) or left (multiply by 2).
- **Hex output:** the last answer is written in base 16.

## Step-by-Step Explanation

![The binhexa challenge page](images/challenge-overview.png)

### Step 1: Connect and read the numbers

```text
Binary Number 1: 00110110
Binary Number 2: 00010001
```

In Python:

```python
b1 = int("00110110", 2)   # 54
b2 = int("00010001", 2)   # 17
```

### Step 2: Read each operation carefully

The text tells you what to do:

- `Perform the operation on Binary Number 1&2.` -> use both numbers.
- `Perform a right shift of Binary Number 2 by 1 bits.` -> `b2 >> 1`.
- `Perform a left shift of Binary Number 1 by 2 bits.` -> `b1 << 2`.

```python
def apply_op(op, a, b):
    if op == "&": return a & b
    if op == "|": return a | b
    if op == "^": return a ^ b
    if op == "+": return a + b
    if op == "*": return a * b
    if op == ">>": return a >> b
    if op == "<<": return a << b
```

### Step 3: Send binary answers

```python
answer = bin(result)[2:]     # no "0b" prefix
```

Example: `54 * 17 = 918` -> `bin(918)[2:]` = `1110010110`.

### Step 4: Final hexadecimal answer

```text
Enter the results of the last operation in hexadecimal:
```

```python
hex_answer = format(result, "X")   # for example "A591"
```

```text
Correct answer!
The flag is: academy{b1tw^3se_0p3eR@tI0n_su33essFuL_da08c409}
```

## Result

```text
academy{b1tw^3se_0p3eR@tI0n_su33essFuL_da08c409}
```

## What We Learned

- `int(x, 2)`, `bin(n)` and `format(n, "X")` convert between bases.
- Bitwise operations work on the binary form of a number.
- Reading the question text carefully is as important as the math.
