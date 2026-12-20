# Commitment Issues

## Overview

This is an easy **General Skills** challenge from **picoCTF 2024**, made by *Jeffery John*.

The description says: "I accidentally wrote the flag down. Good thing I deleted it!"

Deleting a file in a new commit does not remove it from Git history. The old version is still there.

## Goal

Find a deleted file inside the Git history.

## Tools Used

| Tool | What it does |
| --- | --- |
| `unzip` | Extracts the repository. |
| `git log` | Lists commits. |
| `git show <commit>:<file>` | Prints a file as it was in an old commit. |

## Important Concepts

- **Deletion in Git:** a new commit records that the file is gone, but old commits still hold it.
- **Commit hash:** a unique ID for each commit, like `72b1219`.
- **Object storage:** Git stores every version of every file.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The Commitment Issues challenge page](images/challenge-overview.png)

### Step 1: Extract and enter the repo

```bash
unzip challenge.zip -d commitment-issues
cd commitment-issues
```

### Step 2: Read the log

```bash
git log --oneline
```

```text
1e5983e remove sensitive info
72b1219 create flag
```

The message "remove sensitive info" is a big hint.

### Step 3: Look at the older commit

```bash
git show 72b1219
```

or directly:

```bash
git show 72b1219:message.txt
```

```text
academy{s@n1t1z3_a001ab89}
```

## Result

```text
academy{s@n1t1z3_a001ab89}
```

## What We Learned

- Deleting a file does not delete its history.
- Read the commit messages: they often tell you where to look.
- If real secrets were committed, you must rewrite history and rotate the secret, not just delete the file.
