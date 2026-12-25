# bytemancy 1

## Overview

This is an easy **General Skills** challenge from **picoCTF 2026**, made by *LT 'syreal' Jones*.

It is the same game as `bytemancy 0`, but the server asks for the same ASCII character **1751 times** in a row, with no spaces:

```text
Send me ASCII DECIMAL 101 1751 times, side-by-side, no space.
```

Typing 1751 characters by hand is not a good idea. This challenge teaches you to let a program do the boring part.

## Goal

Send a long, exact sequence of bytes to a network service.

## Tools Used

| Tool | What it does |
| --- | --- |
| A browser | Launches the instance and shows host and port. |
| `python` | Builds the long string and talks to the server. |
| `nc` | Alternative: connect and paste the data. |

## Important Concepts

- **ASCII 101** is the letter `e`.
- **String multiplication:** in Python, `"e" * 1751` makes 1751 copies.
- **Socket:** a connection between your program and a server.

The provided `app.py` checks:

```python
if user_input == "\\x65" * 1751:
    print(open("./flag.txt", "r").read())
```

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The bytemancy 1 challenge page](images/challenge-overview.png)

### Step 1: Launch the instance

Open the challenge page and click **Launch Instance**. Read the connection line, for example:

```text
$ nc xebec.cylabacademy.net 44374
```

Your host and port will be different.

### Step 2: Send the bytes

With `nc` you can generate the text and pipe it:

```bash
python -c "print('e' * 1751)" | nc xebec.cylabacademy.net 44374
```

Or use a small Python script:

```python
import socket
host, port = "xebec.cylabacademy.net", 44374
with socket.create_connection((host, port), timeout=10) as sock:
    sock.sendall(b"e" * 1751 + b"\n")
    sock.shutdown(socket.SHUT_WR)
    print(sock.recv(65536).decode(errors="replace"))
```

### Step 3: Read the flag

```text
==> academy{h0w_m4ny_e's???_6d2c0ba1}
```

## Result

```text
academy{h0w_m4ny_e's???_6d2c0ba1}
```

## What We Learned

- ASCII 101 is `e`, and repetition is easy for a program.
- Python can build and send exact byte sequences.
- Never repeat a long manual action: automate it.
