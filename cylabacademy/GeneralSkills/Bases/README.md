# Bases

## Overview

This is an easy **General Skills** challenge from **picoCTF 2019**, made by *Sanjay C and Danny T*.

The challenge shows this text:

```text
bDNhcm5fdGgzX3IwcDM1
```

and says: "I think it has something to do with bases."

The text uses letters, digits, and no spaces. It looks like Base64.

## Goal

Recognize an encoding and decode it.

## Tools Used

| Tool | What it does |
| --- | --- |
| `base64` | Decodes Base64 text. |
| `python` | Alternative decoder. |

## Important Concepts

- **Base64:** an encoding that uses 64 characters (A-Z, a-z, 0-9, +, /) and `=` padding.
- **Encoding:** a reversible change of form, not encryption.

## Step-by-Step Explanation

![The Bases challenge page](images/challenge-overview.png)

### Decode

```bash
echo bDNhcm5fdGgzX3IwcDM1 | base64 -d
```

or:

```python
import base64
print(base64.b64decode("bDNhcm5fdGgzX3IwcDM1").decode())  # l3arn_th3_r0p35
```

### Read the result

`l3arn_th3_r0p35` is leetspeak for "learn the ropes". The `3` looks like `e`, `0` like `o`, `5` like `s`.

## Result

```text
academy{l3arn_th3_r0p35}
```

The flag was checked on the platform.

## What We Learned

- A string of mixed letters and digits with `=` padding is often Base64.
- `base64 -d` is enough to decode it.
- Leetspeak replaces letters with similar-looking numbers.
