# strings it

## Overview

This is an easy **General Skills** challenge from **picoCTF 2019**, made by *Sanjay C and Danny Tunitis*.

You get one binary file. The flag is inside it, but the file is not plain text. The challenge asks: can you find the flag **without running the program**?

## Goal

Learn to read readable text from a binary file, without executing it.

## Tools Used

| Tool | What it does |
| --- | --- |
| `strings` | Prints the runs of readable characters found in any file. |
| `grep` | Filters the output to the part you want. |

## Important Concepts

- **Binary file:** a file made mostly of machine code and data, not text. It can contain small pieces of readable text.
- **Static analysis:** looking at a file without running it. This is the safe first step for unknown programs.
- **Why not run it?** An unknown program can do anything on your computer. Reading its text is safe.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The strings it challenge page](images/challenge-overview.png)

### Step 1: Download the file

Click the file link on the challenge page. The file is named `strings` and is about 765 KB.

### Step 2: Extract the readable text

```bash
strings strings | grep academy
```

- `strings` scans the file and prints every sequence of printable characters.
- `grep academy` keeps only the lines that contain the word `academy`.

You can also use a Python one-liner if `strings` is not installed:

```bash
python -c "import re,sys; d=open('strings','rb').read(); print('\n'.join(m.decode() for m in re.findall(rb'[ -~]{4,}', d)))" | grep academy
```

### Step 3: Read the result

```text
academy{5tRIng5_1T_80c90f40}
```

## Result

```text
academy{5tRIng5_1T_80c90f40}
```

## What We Learned

- `strings` quickly shows text hidden in a binary.
- You can often solve a challenge without ever running the program.
- Never run an unknown binary just to "see what happens".
