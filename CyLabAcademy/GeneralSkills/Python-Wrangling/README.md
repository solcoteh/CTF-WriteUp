# Python Wrangling

## Overview

This is a **General Skills** challenge from **picoCTF 2021**, made by *syreal*.

You get three files:

- `ende.py` - a small encrypt/decrypt script,
- `password.txt` - the password,
- `flag.txt.en` - the encrypted flag.

The script uses **Fernet** from the `cryptography` library.

## Goal

Understand the script, use it (or reproduce it), and decrypt the flag.

## Tools Used

| Tool | What it does |
| --- | --- |
| `python` | Runs or reproduces the script. |
| `cryptography` (`Fernet`) | Authenticated symmetric encryption. |

## Important Concepts

- **Symmetric encryption:** one key encrypts and decrypts.
- **Fernet:** a high-level recipe from the `cryptography` library. Its key is 32 bytes, encoded as URL-safe Base64 (44 characters).
- **Deriving the key:** `ende.py` takes the password text, Base64-encodes it, and uses that as the Fernet key.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The Python Wrangling challenge page](images/challenge-overview.png)

### Step 1: Read the script

```python
ssb_b64 = base64.b64encode(sim_sala_bim.encode())
c = Fernet(ssb_b64)
...
data_c = c.decrypt(data.encode())
```

`sim_sala_bim` is the password. In the `-d` mode it comes from `password.txt` (or from the command line).

### Step 2: Decrypt

The safe way is to run the script with the `-d` option:

```bash
python ende.py -d flag.txt.en
```

It asks for the password. Paste the content of `password.txt`.

If you want to reproduce it yourself:

```python
import base64
from cryptography.fernet import Fernet
password = open("password.txt").read().strip()
key = base64.b64encode(password.encode())
enc = open("flag.txt.en").read()
print(Fernet(key).decrypt(enc.encode()).decode())
```

## Result

```text
academy{4p0110_1n_7h3_h0us3_512c34be}
```

## What We Learned

- Symmetric encryption needs the same key on both sides.
- A "password" can be turned into a real key by a simple derivation.
- Authenticated encryption (Fernet) also detects modified data.
