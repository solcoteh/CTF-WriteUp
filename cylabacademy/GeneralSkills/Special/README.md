# Special

## Overview

This is a **Medium General Skills** challenge from **picoCTF 2023**, made by *LT 'syreal' Jones*.

After logging in, you do not get a normal shell. You get "Special", the "Spell Checked Interface for Affecting Linux": every command is automatically spell-checked and capitalized.

The trick is to run a command that still works after that "correction".

## Goal

Learn how shell quoting and filtering interact, and get a working command through a bad filter.

## Tools Used

| Tool | What it does |
| --- | --- |
| `ssh` | Connects to the challenge. |
| A pipe (`|`) | Sends test input to the interface. |

## Important Concepts

- **Input filter:** a program that changes or rejects what you type.
- **Capitalization:** `ls` becomes `Ls`, which is not a command.
- **Shell syntax:** redirections (`< file cmd`) and command positions decide which word is the command.
- **Autocorrect:** the interface also replaced some tokens with English words.

## Step-by-Step Explanation

![The Special challenge page](images/challenge-overview.png)

### What was tried

```text
ls                          -> "Ls", not found
/bin/ls                     -> "Absolutely not paths like that, please!"
''ls -la                    -> I'll la        (autocorrected)
x;cat flag.txt              -> Cat flag.txt   (first part removed)
$0                          -> I               (replaced)
>tmp pwd                    -> Ex cat          (replaced)
<flag.txt cat               -> tried to open flag.txt (redirection worked!)
```

The important discovery: a **redirection** at the start of the line survives, and the command word after it is not capitalized:

```text
<file cat
```

This runs `cat` with `file` as standard input. The problem is that `flag.txt` was not found in the home directory, and absolute paths are rejected.

## Status

**Not solved.** No flag was recovered. The filter rewrites tokens in ways that were not fully mapped, and the flag file location was not found before the session ended.

## What We Learned

- Filters that "correct" input can often be understood by testing one character class at a time.
- Shell grammar matters: the first word is not always the command.
- Never assume a filter is a security boundary.

## Notes for the Next Attempt

- Map the filter exactly: send one token at a time and record the echo.
- Try to find the flag path with redirection tricks (`<.bashrc ls` style).
