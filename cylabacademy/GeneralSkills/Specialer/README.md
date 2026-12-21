# Specialer

## Overview

This is a **Medium General Skills** challenge from **picoCTF 2023**, made by *LT 'syreal' Jones, et al.*.

It is the "exclusive version" of Special: a shell with fewer features and its own restrictions. The description jokes that the spell checker was removed because people complained.

## Goal

Find a way to run commands and read the flag in a restricted shell.

## Tools Used

| Tool | What it does |
| --- | --- |
| `ssh` | Connects to the challenge. |
| Shell built-ins and expansion | The only allowed tools. |

## Important Concepts

- **Restricted shell:** a shell that blocks some commands or characters.
- **Built-ins:** commands inside the shell itself, such as `echo`, `cd`, `read` and `exec`.
- **Escaping a restriction:** using features that the filter did not consider.

## Step-by-Step Explanation

![The Specialer challenge page](images/challenge-overview.png)

The instance was not launched for this write-up, so there is no captured terminal output.

The expected approach:

1. Log in and see what is blocked.
2. Test built-ins one by one.
3. Look for a file reader or a way to start another shell.
4. Read the flag file.

## Status

**Not solved.** No flag was recovered. The instance was not launched in this session.

## What We Learned

- Restricting a shell is difficult, because shells have many features.
- Built-ins are often overlooked by filters.
- Documenting exactly what a filter blocks is the first step.

## Notes for the Next Attempt

- Try `exec`, `read`, `.` (source), `printf`, and globbing.
- Check if another binary can be reached through a variable or a glob.
