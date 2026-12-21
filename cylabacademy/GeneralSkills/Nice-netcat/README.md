# Nice netcat...

## Overview

This is an easy **General Skills** challenge from **picoCTF 2021**, made by *syreal*.

A server speaks in numbers instead of English. Each line is a decimal ASCII code. Your job is to turn the numbers back into text.

## Goal

Read data from a network service and decode it.

## Tools Used

| Tool | What it does |
| --- | --- |
| `nc` | Connects to the server. |
| `python` | Converts the numbers to characters. |

## Important Concepts

- **ASCII code:** a number for each character. `97` is `a`, `10` is a newline.
- **Decimal:** ordinary base-10 numbers.
- **Decoding:** mapping each number to `chr(number)`.

## Step-by-Step Explanation

![The Nice netcat... challenge page](images/challenge-overview.png)

### Step 1: Connect

```bash
nc chatelaine.cylabacademy.net <port>
```

The output is one number per line:

```text
97
99
97
100
...
```

### Step 2: Decode

Use a small Python script:

```python
import socket
host, port = "chatelaine.cylabacademy.net", 18690
with socket.create_connection((host, port), timeout=10) as s:
    data = b""
    while True:
        chunk = s.recv(4096)
        if not chunk:
            break
        data += chunk
print("".join(chr(int(n)) for n in data.split()))
```

What it does:

- `data.split()` splits the text into number tokens.
- `int(n)` reads each token as a decimal number.
- `chr(...)` turns the number into a character.
- `"".join(...)` builds the final string.

## Result

```text
academy{g00d_k1tty!_n1c3_k1tty!_608cb}
```

## What We Learned

- Network services can send any bytes, not only normal text.
- ASCII codes are easy to convert with `chr()`.
- Reading the data first, and then decoding, is a good habit.
