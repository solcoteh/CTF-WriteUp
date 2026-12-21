# ABSOLUTE NANO

## Overview

This is a **Medium General Skills** challenge from **picoCTF 2026**, made by *Darkraicg492*.

The description says: "You have complete power with nano. Think you can get the flag?"

`nano` is a simple terminal text editor. Like most editors, it can read files, insert them and run helper commands. If a user can run `nano` as root, the user can usually read anything.

## Goal

Use nano to read a file that belongs to root.

## Tools Used

| Tool | What it does |
| --- | --- |
| `ssh` | Connects to the challenge machine. |
| `nano` | Editor, with `Ctrl+R` (read file) and `Ctrl+T` (execute). |
| `sudo -l` | Shows allowed commands. |

## Important Concepts

- **Editor escape:** editors can open files and run commands, so `sudo nano` is nearly `sudo shell`.
- **`Ctrl+R`:** in nano, insert another file into the buffer.
- **`Ctrl+T`:** in nano, run a command (if enabled).
- **Interactive program:** nano needs a real terminal (a pty).

## Step-by-Step Explanation

![The ABSOLUTE NANO challenge page](images/challenge-overview.png)

The instance was not launched for this write-up.

The expected path is:

1. Launch the instance and log in with SSH.
2. Run `sudo -l` to see what is allowed.
3. Start `sudo nano`.
4. Press `Ctrl+R`, type the path of the root flag (for example `/root/flag.txt`), press Enter.
5. The file is inserted into the editor, and you can read it. `Ctrl+O` can save it somewhere you own.

## Status

**Not solved.** No flag was recovered. This challenge needs an interactive terminal session (nano uses the whole screen), and the instance was not launched in this environment.

## What We Learned

- Allowing an editor through sudo gives root access in practice.
- Interactive programs need a pty, not a simple pipe.
- Defenders should use `sudoedit` with a fixed file list, never `sudo nano`.

## Notes for the Next Attempt

- Use a pty driver (for example Python's `pty` module) to talk to nano.
- Read the flag and save it to your home directory with `Ctrl+O`.
