# Wave a flag

## Overview

This is an easy **General Skills** challenge from **picoCTF 2021**, made by *syreal*.

You get a small Linux program named `warm`. The challenge asks if you can invoke help flags for a tool or binary. The program says it has "extraordinarily helpful information".

## Goal

Find the flag in the program's help output.

## Tools Used

| Tool | What it does |
| --- | --- |
| `strings` | Reads the readable text from the binary. |
| `chmod` / `./warm -h` | The "intended" way, if you trust the program and your environment allows it. |

## Important Concepts

- **Command-line flag:** an option like `-h` or `--help` that asks a program to show help.
- **Static vs dynamic analysis:** you can read the program (static) or run it (dynamic). This repository follows a static-first rule.
- **ELF:** the standard executable file format on Linux.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The Wave a flag challenge page](images/challenge-overview.png)

### Step 1: Download the file

Click the link on the challenge page. You get a file named `warm`.

### Step 2: Read the help text without running it

```bash
strings warm | grep -A2 -i help
```

The binary contains this text:

```text
Hello user! Pass me a -h to learn what I can do!
-h
Oh, help? I actually don't do much, but I do have this flag here: academy{b1scu1ts_4nd_gr4vy_f0ec5a4}
```

The flag is inside the help message. We did not need to execute anything.

### Step 3 (optional): The intended path

On a trusted picoCTF binary, the classic solution is:

```bash
chmod +x warm
./warm -h
```

Only do this in an isolated environment, and only when you trust the file. In this write-up we used the static path.

## Result

```text
academy{b1scu1ts_4nd_gr4vy_f0ec5a4}
```

## What We Learned

- Help texts often contain useful information, including secrets.
- `strings` can reveal the help text without executing the program.
- Running unknown code is a risk. Read first, run later, and only in a safe place.
