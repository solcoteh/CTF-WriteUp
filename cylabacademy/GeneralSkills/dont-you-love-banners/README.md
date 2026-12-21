# dont-you-love-banners

## Overview

This is a **Medium General Skills** challenge from **picoCTF 2024**, made by *Loic Shema and syreal*.

The description is short: "Can you abuse the banner?"

The instance has two ports. One service leaks information in its banner. The other asks a few questions and then gives a shell.

## Goal

Use leaked banner information to log in and then find the flag in `/root`.

## Tools Used

| Tool | What it does |
| --- | --- |
| `nc` | Connects to the two services. |
| `ssh` | Optional, if a login is offered. |

## Important Concepts

- **Banner grabbing:** reading the greeting that a service sends.
- **Information leak:** a banner can reveal a version, a hostname, or a password.
- **Privilege escalation:** getting from a normal user to root.

## Step-by-Step Explanation

![The dont-you-love-banners challenge page](images/challenge-overview.png)

### What was found

1. Connecting to the first port gave an SSH-style banner that contained a password.
2. The second service asked three questions:
   - "what is the password?" -> the leaked password,
   - "What is the top cyber security conference in the world?" -> `DEF CON`,
   - "the first hacker ever was known for phreaking..., who was it?" -> `John Draper`.
3. After the answers, the service opened a shell as `player@challenge`.
4. `ls -la` showed `banner` and `text` in the home folder. `/root/flag.txt` was `-rwx------ root root`.
5. `sudo` was not installed, so there was no simple escalation.
6. Reading `/root/script.py` (mode `-rw-r--r--`) unexpectedly closed the connection.

## Status

**Partially solved; flag not obtained.** The login and shell worked, but privilege escalation to read `/root/flag.txt` was not completed. The session also dropped while inspecting the root script.

## What We Learned

- Banners can leak secrets.
- A normal-user shell is not the end; you still need a privilege path.
- If a command kills your session, reconnect and try a safer read (`head`, `base64`, or a copy to `/tmp`).

## Notes for the Next Attempt

- Inspect `banner` and `text` carefully: the challenge title points at them.
- Check if the root script reads the banner file and runs it.
- Look for world-writable files or cron jobs.
