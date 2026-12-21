# useless

## Overview

This is a **General Skills** challenge from **picoCTF 2023**, made by *Loic Shema*.

You log in to a Linux machine. In the home folder there is a script named `useless`. It is a small calculator: `add`, `sub`, `mul`, `div`. If the arguments are wrong, it says "Read the code first" or "Read the manual".

The hint is one word: `man`. The flag is hidden in the manual page of the script.

## Goal

Learn to read a script and its manual page.

## Tools Used

| Tool | What it does |
| --- | --- |
| `ssh` | Logs in to the machine. |
| `cat` | Reads the script. |
| `man` | Shows the manual page of a command. |

## Important Concepts

- **Shell script:** a text file with commands, run by `bash`.
- **Man page:** the built-in documentation for a command.
- **Local documentation:** manual pages live in folders such as `/usr/share/man`.

## Step-by-Step Explanation

![The useless challenge page](images/challenge-overview.png)

### Step 1: Log in and read the script

```bash
ssh -p <port> picoplayer@<host>
cat useless
```

```bash
#!/bin/bash
# Basic mathematical operations via command-line arguments
if [ $# != 3 ]
then
  echo "Read the code first"
else
  if [[ "$1" == "add" ]]; then sum=$(( $2 + $3 )) ...
```

The script only does arithmetic.

### Step 2: Read the manual

```bash
man useless
```

If `man` opens a pager, press `q` to quit. In a non-interactive session:

```bash
MANPAGER=cat man useless
```

At the bottom of the page:

```text
Authors
       This script was designed and developed by Cylab Africa

       academy{us3l3ss_ch4ll3ng3_3xpl0it3d_3508}
```

### Step 3: Why this works

Manual pages are plain text files installed on the system. Someone added a `useless.1` page that contains the flag. Reading documentation is part of the challenge.

You can also search the man folders directly:

```bash
grep -r academy /usr/share/man 2>/dev/null
```

## Result

```text
academy{us3l3ss_ch4ll3ng3_3xpl0it3d_3508}
```

## What We Learned

- A script can have its own manual page.
- `man` and `--help` are good first steps with an unknown command.
- Documentation files are normal files on disk.
