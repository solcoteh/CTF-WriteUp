# Obedient Cat

## Overview

This is an easy **General Skills** challenge from **picoCTF 2021**, made by *syreal*.

The challenge gives you one small file. The file is named `flag`. The task is simple: find the flag inside it.

The challenge text says:

> "This file has a flag in plain sight (aka "in-the-clear")."

"Plain sight" means the flag is not hidden. It is not encrypted. It is not inside a password-protected archive. It is just text in the file.

## Goal

Download the provided file and read the flag from it.

This challenge teaches a very common first step in security work: **look at the data you were given before you try anything clever**.

## Tools Used

| Tool | What it does |
| --- | --- |
| A web browser | Opens the challenge page and downloads the file. |
| `cat` | Prints the contents of a file in the terminal. |

You can use any terminal: Linux, macOS, or Windows PowerShell.

## Important Concepts

- **Plain text**: data that humans can read directly, such as letters, numbers, and punctuation. No special program is needed to understand it.
- **"In the clear"**: information that is stored or sent without encryption. Anyone who can read the file can read the information.
- **`cat`**: a short command that prints a file to the screen. The name comes from "concatenate", but for one file it just shows the contents.
- **Flag format**: on CyLab Academy, flags look like `academy{...}`. The text inside the braces is different for every challenge.

## Step-by-Step Explanation

### Step 1: Open the challenge

Open the General Skills category in the CyLab Academy Challenge Library and choose **Obedient Cat**.

You can see the challenge page in the screenshot below.

![The Obedient Cat challenge page](images/challenge-overview.png)

### Step 2: Download the file

The challenge page shows one file link, named `flag`.

Click the link. The browser downloads the file. It is a very small file (34 bytes).

Put the file in a folder where you can find it. For example:

```text
Downloads/flag
```

### Step 3: Read the file

Open a terminal in the folder that contains the file.

On Linux or macOS, run:

```bash
cat flag
```

On Windows PowerShell, run:

```powershell
Get-Content flag
```

`cat` reads the file and prints every byte to the screen.

### Step 4: Read the result

The output is:

```text
academy{s4n1ty_v3r1f13d_d7fc0804}
```

That is the flag. The text inside the braces, `s4n1ty_v3r1f13d_d7fc0804`, can be read as "sanity verified" plus a short random part.

## Result

The flag is:

```text
academy{s4n1ty_v3r1f13d_d7fc0804}
```

It was read directly from the provided file. No decoding, guessing, or brute force was needed.

## What We Learned

- Always inspect the files you are given. Many challenges start with a simple file read.
- `cat` is one of the most useful commands in a terminal.
- "In the clear" means "not protected by encryption". If you see that phrase, look for readable text.
- A small file can be opened safely with a text command. Be careful with unknown files: never run an unknown program just to see what it does.
