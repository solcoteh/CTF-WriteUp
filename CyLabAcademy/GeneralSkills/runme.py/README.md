# runme.py

## Overview

This is an easy **General Skills** challenge from **Beginner picoMini 2022**, made by *Sujeet Kumar*.

You get one short Python script. The challenge says: run it to get the flag.

## Goal

Understand what the script does and find the flag.

## Tools Used

| Tool | What it does |
| --- | --- |
| A text editor | Reads the script. |
| `python` | Runs it, if you choose to. |

## Important Concepts

- **Source code:** the human-readable text of a program.
- **Reading before running:** you can often see the result directly in the code.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The runme.py challenge page](images/challenge-overview.png)

### Step 1: Read the file

```python
#!/usr/bin/python3
################################################################################
# Python script which just prints the flag
################################################################################

flag ='academy{run_s4n1ty_run}'
print(flag)
```

### Step 2: Decide

The script only assigns a string and prints it. There is nothing else in it. Running it would print the same string you can already read.

If you want to run it:

```bash
python runme.py
```

## Result

```text
academy{run_s4n1ty_run}
```

## What We Learned

- Always read a script before you run it.
- A program that "prints the flag" often just contains the flag.
- Simple code is easy to check by eye.
