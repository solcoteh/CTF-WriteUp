# repetitions

## Overview

This is an easy **General Skills** challenge from **picoCTF 2023**, made by *Theoneste Byagutangaza*.

The downloaded file `enc_flag` looks like Base64 text. It is Base64, but it was encoded again and again, several times. Each layer hides the next one.

## Goal

Decode the layers until readable text appears.

## Tools Used

| Tool | What it does |
| --- | --- |
| `base64` | Decodes Base64 text. |
| `python` | Repeats the decoding automatically. |

## Important Concepts

- **Encoding vs encryption:** encoding changes the form of data and is reversible by anyone. Encryption needs a key.
- **Base64:** a way to write binary data using only letters, digits, `+`, `/` and `=`.
- **Nested encoding:** the output of one encoding is the input of the next.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The repetitions challenge page](images/challenge-overview.png)

### Step 1: Look at the file

```text
Vm1wR1lXRXhVWGxTYTJScVVsZG9XRmx0ZUV0ak1WbDNZVVpPYWxKdFVsaFpWVlUxWVZaS1ZWWnVh
RmRXZWtab1dWWmtSMk5yTlZWWApiVVpUVm10d1VWZFdVa2RpYlZaWFZtNVdVZ3BpU0VKeldWUkNk
...
```

The text uses only Base64 characters and ends with `=`.

### Step 2: Decode one layer

```bash
base64 -d enc_flag
```

The output is again Base64-looking text.

### Step 3: Repeat until it stops

```bash
python - <<'EOF'
import base64
data = open("enc_flag").read().strip()
for layer in range(20):
    data = base64.b64decode(data).decode().strip()
    if data.startswith("academy{"):
        print("layers:", layer + 1)
        print(data)
        break
EOF
```

The loop stops as soon as the text starts with the flag prefix.

## Result

```text
academy{base64_n3st3d_dic0d!n8_d0wnl04d3d_e00435ea}
```

## What We Learned

- Encoding is not protection. Anyone can undo it.
- When output still looks encoded, repeat the same step.
- A small loop is better than doing the same command ten times by hand.
