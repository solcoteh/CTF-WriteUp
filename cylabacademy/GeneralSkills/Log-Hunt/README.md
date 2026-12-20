# Log Hunt

## Overview

This is a **General Skills** challenge from **picoMini by CMU-Africa**, made by *Yahaya Meddy*.

You get a server log file. The log contains many normal messages, and some lines contain pieces of the flag. The pieces are repeated and mixed with noise.

## Goal

Collect the flag pieces in the right order and remove duplicates.

## Tools Used

| Tool | What it does |
| --- | --- |
| `grep` | Finds lines with a pattern. |
| `sort -u` or a small script | Removes repeated pieces. |

## Important Concepts

- **Log file:** a text record of events, line by line.
- **Pattern extraction:** pull only the useful part out of each line.
- **Deduplication:** keep the first occurrence of each value.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The Log Hunt challenge page](images/challenge-overview.png)

### Step 1: Find the interesting lines

```bash
grep "FLAGPART" server.log
```

```text
[1990-08-09 10:00:10] INFO FLAGPART: academy{us3_
[1990-08-09 10:00:10] INFO FLAGPART: y0urlinux_
[1990-08-09 10:00:10] INFO FLAGPART: sk1lls_
[1990-08-09 10:00:10] INFO FLAGPART: sk1lls_
...
```

### Step 2: Extract and deduplicate, keeping order

```python
import re
log = open("server.log", errors="replace").read()
parts = re.findall(r"FLAGPART:\s*(\S+)", log)
seen, flag = set(), ""
for part in parts:
    if part not in seen:
        seen.add(part)
        flag += part
print(flag)
```

### Step 3: Why order matters

`sort -u` sorts alphabetically and would scramble the flag. Use "first occurrence" order instead.

## Result

```text
academy{us3_y0urlinux_sk1lls_cedfa5fb}
```

## What We Learned

- Logs often hide secrets in plain text.
- Extraction and deduplication are two different steps.
- Keep the original order when the data is a sequence.
