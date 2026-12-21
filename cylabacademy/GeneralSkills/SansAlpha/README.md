# SansAlpha

## Overview

This is a **Medium General Skills** challenge from **picoCTF 2024**, made by *syreal*.

The description: "The Multiverse is within your grasp! Unfortunately, the server that contains the secrets of the multiverse is in a universe where keyboards only have numbers and (most) symbols."

That means: the shell does not accept letters. You must still run commands and read files.

## Goal

Learn how a shell expands variables, globs, and special parameters, using only symbols and numbers.

## Tools Used

| Tool | What it does |
| --- | --- |
| `ssh` | Connects to the restricted shell. |
| Shell expansion | `$0`, `$?`, `${#VAR}`, `*`, `?`, `[ ]` |

## Important Concepts

- **`$0`:** the name of the current shell (often `/bin/bash` or `sh`).
- **Globbing:** `*` matches file names, `?` matches one character, `[a-z]` matches a range.
- **Variable slicing:** `${PATH:1:1}` returns one character of a variable.
- **No letters needed:** the shell expands these before it runs a command.

Example ideas:

```text
$0                 # runs the shell itself
${PWD:0:1}         # the first character of the current path
*                  # all files in the current folder
```

## Step-by-Step Explanation

![The SansAlpha challenge page](images/challenge-overview.png)

The instance was not launched for this write-up, so there is no captured terminal output.

A typical approach:

1. Launch the instance and connect.
2. Find what you can run: try `$0` to start a shell, or `?` and `*` to see files.
3. Build command names from existing files or variables, for example `/*/???/??`.
4. Read the flag with a command whose letters come from expansion.

## Status

**Not solved.** No flag was recovered. The instance was not launched in this session, and this challenge needs a long interactive session in a restricted shell.

## What We Learned

- A shell is a small programming language: it expands variables and patterns before running anything.
- Restrictions based on "no letters" are hard to keep strict.
- Understanding expansion is useful in normal Linux work too.

## Notes for the Next Attempt

- Use `$0` to get a normal shell if it is allowed.
- Use `*` and `?` to reach binaries under `/usr/bin`.
- Check `$PATH`, `$PWD`, and `$?`.
