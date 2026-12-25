# HashingJobApp

## Overview

This is an easy **General Skills** challenge from **Beginner picoMini 2022**, made by *LT 'syreal' Jones*.

A server gives you a short text and an algorithm name (md5, sha1, or sha256). You must send back the hash of that text. It repeats a few times. If all answers are correct, it prints the flag.

## Goal

Practice hashing text and automating an interactive service.

## Tools Used

| Tool | What it does |
| --- | --- |
| `nc` | Connects to the service. |
| `python` + `hashlib` | Computes the hashes. |
| `md5sum` / `sha1sum` / `sha256sum` | Shell alternatives. |

## Important Concepts

- **Hash function:** takes any data and returns a fixed-size fingerprint.
- **One-way:** you cannot easily go from the hash back to the text.
- **Deterministic:** the same input always gives the same hash.
- **Hex digest:** the usual text form of a hash, for example `7339bcec...`.

## Step-by-Step Explanation

![The HashingJobApp challenge page](images/challenge-overview.png)

### Step 1: Connect

```bash
nc chatelaine.cylabacademy.net <port>
```

```text
Please md5 hash the text between quotes, excluding the quotes: 'killer whales'
Answer:
```

### Step 2: Hash the text

```bash
echo -n "killer whales" | md5sum
```

```text
7339bcecf2fe2c278ef6e90586669fbc  -
```

`-n` is important: without it, `echo` adds a newline and the hash changes.

### Step 3: Automate

```python
import hashlib, re, socket
host, port = "chatelaine.cylabacademy.net", 42827
with socket.create_connection((host, port), timeout=10) as s:
    s.settimeout(4)
    buf = ""
    while True:
        while "Answer: " not in buf:
            try:
                chunk = s.recv(4096)
            except socket.timeout:
                break
            if not chunk:
                break
            buf += chunk.decode()
        if "Answer: " not in buf:
            print(buf)
            break
        block, buf = buf.split("Answer: ", 1)
        m = re.search(r"Please (\\w+) hash the text between quotes, excluding the quotes: '([^']*)'", block)
        algo, text = m.group(1), m.group(2)
        s.sendall(hashlib.new(algo, text.encode()).hexdigest().encode() + b"\\n")
```

### Step 4: Read the flag

```text
Correct.
academy{4ppl1c4710n_r3c31v3d_467e06bf}
```

## Result

```text
academy{4ppl1c4710n_r3c31v3d_467e06bf}
```

## What We Learned

- `hashlib.new(name, data)` supports md5, sha1 and sha256 with one call.
- A hash is exact: one extra newline changes everything.
- A simple loop can answer an interactive service automatically.
