# FANTASY CTF

## Overview

This is an easy **General Skills** challenge from **picoCTF 2025**, made by *syreal*.

It is a short interactive story. You play as Eibhilin, a student who joins a CTF with her AI helper Nyx. At some points the story asks you to choose an option. The choices teach the basic rules of the competition, and at the end you receive the flag.

## Goal

Read the story, make the right choices, and collect the flag.

## Tools Used

| Tool | What it does |
| --- | --- |
| `nc` (netcat) | Connects to the interactive story server. |

## Important Concepts

- **Interactive fiction:** a text program that waits for your input.
- **Rules of a CTF:** one private account per person, no account sharing, no flag sharing, and no public write-ups before the winners are announced.
- **Press Enter:** many prompts just wait for you to press Enter.

## Step-by-Step Explanation

### Step 1: Open the challenge

![The FANTASY CTF challenge page](images/challenge-overview.png)

Launch the instance and connect:

```bash
nc xebec.cylabacademy.net <port>
```

### Step 2: Follow the story

Keep pressing Enter to continue. The story introduces Eibhilin and Nyx.

### Step 3: First choice - account rules

```text
A) Register multiple accounts
B) Share an account with a friend
C) Register a single, private account
```

Choose **C**. One person, one private account.

### Step 4: Second choice - how to find the flag

```text
A) Play the game
B) Search the Ether for the flag
```

Choose **A**. Play the game and find the flag yourself.

### Step 5: Read the ending

The game finishes and Eibhilin says:

```text
Thanks, Nyx! Here's the flag I found: academy{m1113n1um_3d1710n_e5b05230}
```

## Result

```text
academy{m1113n1um_3d1710n_e5b05230}
```

## What We Learned

- How a CTF account should be used: one account, no sharing.
- Write-ups should wait until the organizers announce the winners.
- Interactive terminal programs are common in CTF challenges.
- Simple choices can carry real rules.
