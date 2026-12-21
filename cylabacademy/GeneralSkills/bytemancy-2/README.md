# bytemancy 2

## Overview

This is a **General Skills** challenge from **picoCTF 2026**, made by *LT 'syreal' Jones*.

The server asks for the **hex byte `0xFF` three times**, side by side, with no space. The trick is that the program reads **raw bytes**, not text. If you type the letters `FF FF FF`, you send four ASCII characters, not one byte.

The provided `app.py` shows the check:

```python
user_input = sys.stdin.buffer.readline().rstrip(b"\n")
if user_input == b"\xff\xff\xff":
    print(open("./flag.txt", "r").read())
```

## Goal

Learn the difference between text like `"FF"` and the raw byte `0xFF`, and send raw bytes over a socket.

## Tools Used

| Tool | What it does |
| --- | --- |
| A browser | Launches the instance. |
| `nc` | Connects to the service. |
| `printf` or `python` | Sends raw bytes. |

## Important Concepts

- **Byte:** 8 bits, value 0-255.
- **Hex notation:** `0xFF` is 255 in decimal.
- **Text vs bytes:** the text `"FF"` is two characters (`F`, `F` = bytes `46 46`). The byte `0xFF` is one character with value 255.
- **`\xff` in Python:** an escape for one byte with value 255.
- **`rstrip(b"\n")`:** removes the final newline byte.

## Step-by-Step Explanation

![The bytemancy 2 challenge page](images/challenge-overview.png)

### Step 1: Launch and connect

```bash
nc xebec.cylabacademy.net <port>
```

```text
Send me the HEX BYTE 0xFF 3 times, side-by-side, no space.
```

### Step 2: Send the raw bytes

With `printf`:

```bash
printf '\xff\xff\xff\n' | nc xebec.cylabacademy.net <port>
```

`printf` converts the escapes to real bytes. `echo` would not: `echo "FF"` sends the letters.

With Python:

```python
import socket
s = socket.create_connection(("xebec.cylabacademy.net", 32841))
s.sendall(b"\xff\xff\xff\n")
print(s.recv(4096).decode())
```

`b"\xff\xff\xff"` is a bytes literal: three bytes, each with value 255.

### Step 3: Read the flag

```text
==> academy{3ff5_4_d4yz_2132258b}
```

## Result

```text
academy{3ff5_4_d4yz_2132258b}
```

## What We Learned

- Hex values and their raw byte equivalents are not the same input.
- Use bytes literals (`b"\xff"`) or `printf` escapes to send exact bytes.
- Always check whether a program reads text or binary data.
