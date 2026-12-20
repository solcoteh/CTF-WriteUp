# First Grep

## Overview

This is an easy **General Skills** challenge from **picoCTF 2019**, made by *Alex Fulton and Danny Tunitis*.

The challenge gives you one text file. The flag is somewhere inside it. The file is small, but reading every line by eye is slow and boring. The challenge hint says there is a better way.

## Goal

Find the flag inside the provided file without reading the whole file by hand.

## Tools Used

| Tool | What it does |
| --- | --- |
| `grep` | Searches text for a word or pattern and prints the matching lines. |
| `file` / `cat` | Optional: check the file type and look at the text. |

## Important Concepts

- **Plain text file:** a file that contains only readable characters.
- **Pattern search:** instead of reading all the text, you describe what you are looking for and let the computer find it.
- **Flag shape:** an academy flag looks like `academy{...}`. The braces make it easy to search for.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The First Grep challenge page](images/challenge-overview.png)

### Step 1: Download the file

Open the challenge page and click the file link. The file is named `file`. It is about 14 KB of text.

### Step 2: Look for the flag pattern

Open a terminal in the folder with the file and run:

```bash
grep -o "academy{.*}" file
```

What each part does:

- `grep` is the search program.
- `-o` means "print only the matching part", not the whole line.
- `"academy{.*}"` is the pattern: the word `academy`, a `{`, any characters, and a `}`.
- `file` is the name of the file to search.

### Step 3: Read the output

```text
academy{grep_is_good_to_find_things_5a514a84}
```

If the file has very long lines, you can also try:

```bash
grep -ao "academy{[^}]*}" file
```

`-a` treats the file as text, and `[^}]*` means "everything until the next `}`".

## Result

```text
academy{grep_is_good_to_find_things_5a514a84}
```

## What We Learned

- `grep` is one of the most useful commands for text and logs.
- Searching for a known shape (`academy{...}`) is faster and safer than reading everything.
- The same idea works on big log files, source code, and captured output.
