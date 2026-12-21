# plumbing

## Overview

This is a **General Skills** challenge from **picoCTF 2019**, made by *Alex Fulton and Danny Tunitis*.

A server sends a very long stream of text. Almost all of it is noise ("Not a flag either", "I don't think this is a flag"...). The flag is somewhere inside. The description asks: can you keep the output from this program and search it?

## Goal

Learn to pipe program output and filter it with `grep`.

## Tools Used

| Tool | What it does |
| --- | --- |
| `nc` | Connects to the server. |
| `grep` | Keeps only the lines you want. |
| `>` (redirection) | Saves output to a file. |

## Important Concepts

- **Pipe (`|`):** sends the output of one program into another.
- **Redirection (`>`):** writes the output to a file instead of the screen.
- **Filtering:** searching a large amount of data for a pattern.
- **Streaming:** the data arrives in many small pieces.

## Step-by-Step Explanation

![The plumbing challenge page](images/challenge-overview.png)

### Step 1: Connect and filter directly

```bash
nc chatelaine.cylabacademy.net <port> | grep academy
```

The `|` sends everything the server prints into `grep`, and `grep` prints only lines with `academy`.

### Step 2: Or save first, then search

```bash
nc chatelaine.cylabacademy.net <port> > output.txt
grep academy output.txt
```

This is useful when you want to keep the data and try several searches.

### Step 3: Python version

```python
import re, socket
host, port = "chatelaine.cylabacademy.net", 16891
with socket.create_connection((host, port), timeout=10) as s:
    s.settimeout(4)
    data = b""
    try:
        while True:
            chunk = s.recv(65536)
            if not chunk:
                break
            data += chunk
    except socket.timeout:
        pass
for m in re.finditer(r"academy\\{[^}]*\\}", data.decode("utf-8", "replace")):
    print(m.group())
```

The output is about 288 KB of text. Only one match is real:

```text
academy{digital_plumb3r_71940b1d}
```

## Result

```text
academy{digital_plumb3r_71940b1d}
```

## What We Learned

- Pipes connect programs: output of one becomes input of another.
- `grep` is the fastest way to find one line in a huge stream.
- Save the raw data if you may need it again.
