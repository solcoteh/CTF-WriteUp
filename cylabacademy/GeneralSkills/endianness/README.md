# endianness

This is a **General Skills** challenge from **picoCTF 2024**, made by *Nana Ama Atombo-Sackey*.

## Overview

The server gives you a random 5-letter word. It asks for two answers:

1. the **little endian** representation,
2. the **big endian** representation.

If both are correct, it prints the flag.

## Goal

Understand byte order and convert a word to hexadecimal in both orders.

## Tools Used

| Tool | What it does |
| --- | --- |
| `nc` | Connects to the server. |
| `python` | Computes the hex strings automatically. |

## Important Concepts

- **Byte:** one character is one byte, written as two hex digits. `e` is `65` in hex.
- **Big endian:** the first byte comes first (the normal reading order).
- **Little endian:** the last byte comes first (reversed order).
- **Word:** a 5-letter string like `ewmhj`.

## Step-by-Step Explanation

![The endianness challenge page](images/challenge-overview.png)

### Step 1: Read the word

```text
Word: ewmhj
```

### Step 2: Convert each character to hex

| char | e | w | m | h | j |
| --- | --- | --- | --- | --- | --- |
| hex | 65 | 77 | 6D | 68 | 6A |

### Step 3: Big endian

Keep the order:

```text
65 77 6D 68 6A  ->  65776D686A
```

### Step 4: Little endian

Reverse the order:

```text
6A 68 6D 77 65  ->  6A686D7765
```

### Step 5: Automate it

```python
import re, socket
host, port = "chatelaine.cylabacademy.net", 31170
with socket.create_connection((host, port), timeout=10) as s:
    data = b""
    while b"Word: " not in data:
        data += s.recv(4096)
    word = s.recv(100).decode().split()[0]
    little = "".join(f"{ord(c):02X}" for c in reversed(word))
    big = "".join(f"{ord(c):02X}" for c in word)
    s.sendall(little.encode() + b"\n")
    s.sendall(big.encode() + b"\n")
    print(s.recv(65536).decode())
```

The exact protocol is simple: send each answer on its own line.

## Result

```text
academy{3ndi4n_sw4p_su33ess_5da2acc3}
```

## What We Learned

- Endianness is about byte order, not character order.
- Hex makes bytes easy to see (`65` = `e`).
- Little endian = reversed big endian for a single word.
- Automating with a socket script is faster and avoids typos.
