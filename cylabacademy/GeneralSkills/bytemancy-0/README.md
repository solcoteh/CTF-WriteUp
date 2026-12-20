# bytemancy 0

## Overview

This is an easy **General Skills** challenge from **picoCTF 2026**, made by *LT 'syreal' Jones*.

You connect to a small server program. It asks you to send three ASCII codes side by side, with no spaces:

```text
Send me ASCII DECIMAL 101, 101, 101, side-by-side, no space.
```

If you send the right bytes, the program prints the flag.

## Goal

Learn what ASCII decimal codes are and how to send exact bytes to a network service.

## Tools Used

| Tool | What it does |
| --- | --- |
| A browser | Launches the challenge instance. |
| `nc` (netcat) | Connects to the server and sends your text. |

## Important Concepts

- **ASCII code:** a number for each character. `101` is the lowercase letter `e`.
- **Byte:** one character is usually one byte.
- **Instance:** a temporary server that runs the challenge program for you.
- **netcat:** a simple tool that opens a TCP connection and lets you type into it.

The provided `app.py` shows the check:

```python
user_input = input('==> ')
if user_input == "\\x65\\x65\\x65":
    print(open("./flag.txt", "r").read())
```

`\x65` is hexadecimal for 101, which is `e`.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The bytemancy 0 challenge page](images/challenge-overview.png)

### Step 1: Launch the instance

Open the challenge page and click **Launch Instance**. Wait a moment. The page then shows a connection line like:

```text
$ nc xebec.cylabacademy.net 29698
```

The host and port change for every instance. Use the values shown on your page.

### Step 2: Connect

In a terminal:

```bash
nc xebec.cylabacademy.net 29698
```

You see the banner and the question.

### Step 3: Send the answer

Type:

```text
eee
```

and press Enter. `e` is ASCII 101, so `eee` is exactly `101, 101, 101` side by side.

If you want to send it in one command:

```bash
printf 'eee\n' | nc xebec.cylabacademy.net 29698
```

### Step 4: Read the flag

```text
==> academy{pr1n74813_ch4r5_544482cc}
```

## Result

```text
academy{pr1n74813_ch4r5_544482cc}
```

## What We Learned

- ASCII maps characters to numbers (`e` = 101).
- `nc` is a simple way to talk to a network service.
- Instances are temporary: the address and port can change.
- The source code tells you exactly what the program expects.
