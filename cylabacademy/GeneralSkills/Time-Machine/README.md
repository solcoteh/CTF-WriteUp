# Time Machine

## Overview

This is an easy **General Skills** challenge from **picoCTF 2024**, made by *Jeffery John*.

You get `challenge.zip`, which contains a small Git repository. The description says the author wrote a note to remember what they were working on. Git remembers everything, including commit messages.

## Goal

Use Git history to find the note.

## Tools Used

| Tool | What it does |
| --- | --- |
| `unzip` | Extracts `challenge.zip`. |
| `git log` | Shows the commit history, including messages. |

## Important Concepts

- **Git repository:** a folder whose history is stored in a hidden `.git` folder.
- **Commit message:** the short text saved with each change.
- **History is data:** a deleted file or a "temporary" message can still be in the history.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The Time Machine challenge page](images/challenge-overview.png)

### Step 1: Extract

```bash
unzip challenge.zip -d time-machine
cd time-machine
```

Find the folder that contains `.git` and go there.

### Step 2: Read the history

```bash
git log --all --oneline --decorate
```

Output:

```text
f3c2856 (HEAD -> master) academy{t1m3m@ch1n3_aaac4598}
```

The only commit message is the flag.

### Step 3: Look at the file too

```bash
git show HEAD:message.txt
```

## Result

```text
academy{t1m3m@ch1n3_aaac4598}
```

## What We Learned

- Git history is a timeline of everything that happened in a repository.
- Commit messages are not secret.
- Never put secrets in a commit, even in a message.
