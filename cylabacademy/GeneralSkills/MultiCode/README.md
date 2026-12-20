# MultiCode

## Overview

This is an easy **General Skills** challenge from **picoCTF 2026**, made by *Yahaya Meddy*.

You get one text file, `message.txt`. The message is not encrypted. It is **encoded** several times, one layer on top of another. The description says: "No encryption, just multiple layers of obfuscation."

## Goal

Peel the layers one by one and read the flag.

## Tools Used

| Tool | What it does |
| --- | --- |
| `python` | Decodes each layer. |
| `base64`, `bytes.fromhex`, `urllib.parse.unquote`, `codecs` | The four decoders used here. |

## Important Concepts

- **Encoding:** a reversible way to change how data looks. No key is needed.
- **Layers:** each decode produces the input of the next one.
- **How to recognize a layer:**
  - Base64: only letters, digits, `+`, `/`, and `=` at the end.
  - Hex: only `0-9a-f`.
  - URL encoding: patterns like `%7B`.
  - ROT13: text where letters look shifted.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The MultiCode challenge page](images/challenge-overview.png)

### Step 1: Base64

```text
NmU3MDZlNzE3MjdhNmMyNTM3NDI2MTcyNjY2NzcyNzE1ZjcyNjE3MDMwNzE3NjYxNzQ1ZjZmNzI3MTZlMzkzNjZmMzIyNTM3NDQ=
```

```python
import base64
text = open("message.txt").read().strip()
text = base64.b64decode(text).decode()
```

```text
6e706e71727a6c2537426172666772715f72617030717661745f6f72716e39366f32253744
```

### Step 2: Hex

```python
text = bytes.fromhex(text).decode()
```

```text
npnqrzl%7Barfgrq_rap0qvat_orqn96o2%7D
```

### Step 3: URL decode

`%7B` is `{` and `%7D` is `}`.

```python
from urllib.parse import unquote
text = unquote(text)
```

```text
npnqrzl{arfgrq_rap0qvat_orqn96o2}
```

### Step 4: ROT13

ROT13 moves each letter 13 places. It is its own inverse.

```python
import codecs
print(codecs.decode(text, "rot13"))
```

## Result

```text
academy{nested_enc0ding_beda96b2}
```

Note: `%7B` must be decoded **before** ROT13. If you apply ROT13 first, the braces turn into `%7O` and `%7Q`.

## What We Learned

- Encoding is not encryption: every layer can be undone.
- Recognizing patterns is the main skill in these challenges.
- Order matters when you stack layers.
