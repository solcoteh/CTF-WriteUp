# Static ain't always noise

## Overview

This is an easy **General Skills** challenge from **picoCTF 2021**, made by *syreal*.

You get a small binary named `static` and a shell script named `ltdis.sh`. The script is a helper: it disassembles the binary and searches the output for flag-like text.

## Goal

Look inside a binary and find the flag without executing it.

## Tools Used

| Tool | What it does |
| --- | --- |
| `strings` | Prints readable text from the binary. |
| `objdump` | Disassembles machine code (used by the helper script). |
| `grep` | Filters the output. |

## Important Concepts

- **Static analysis:** examining a file without running it.
- **Disassembly:** turning machine code back into assembly instructions.
- **String extraction:** many secrets appear as plain text inside binaries.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The Static ain't always noise challenge page](images/challenge-overview.png)

### Step 1: Download both files

`static` is the binary and `ltdis.sh` is a helper script.

### Step 2: Read the script

```bash
cat ltdis.sh
```

It runs `objdump -d` and greps the result for words like `flag`.

### Step 3: Extract the text yourself

```bash
strings static | grep academy
```

```text
academy{d15a5m_t34s3r_b22c5d24}
```

You can also disassemble and search:

```bash
objdump -d static | grep -i flag
```

## Result

```text
academy{d15a5m_t34s3r_b22c5d24}
```

## What We Learned

- `strings` is often the fastest first look at a binary.
- Disassembly is useful when the data is not plain text.
- A helper script is documentation: read it to learn the intended method.
