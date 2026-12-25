# Blame Game

## Overview

This is an easy **General Skills** challenge from **picoCTF 2024**, made by *Jeffery John*.

The description asks: "Someone's commits seems to be preventing the program from working. Who is it?"

Git can show who changed each line of a file. That command is called `git blame`.

## Goal

Use `git blame` to find the person responsible for a line.

## Tools Used

| Tool | What it does |
| --- | --- |
| `unzip` | Extracts the repository. |
| `git log --follow` | Shows the history of one file. |
| `git blame` | Shows the commit and author for every line. |

## Important Concepts

- **`git blame`:** for each line, it shows the last commit that changed it, plus the author.
- **Author metadata:** Git stores a name and an email for every commit.
- **History of one file:** `--follow` keeps tracking the file even if it was renamed.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The Blame Game challenge page](images/challenge-overview.png)

### Step 1: Extract

```bash
unzip challenge.zip -d blame
cd blame
```

### Step 2: Find the history of the program

```bash
git log --follow --oneline -- message.py
```

```text
6512138 optimize file size of prod code
1aa0c08 create top secret project
```

### Step 3: Blame the file

```bash
git blame message.py
```

```text
6512138f (academy{@sk_th3_1nt3rn_4361f04c} 2026-09-23 05:06:46 +0000 1) print("Hello, World!"
```

The author name of commit `6512138` is the flag:

```bash
git show -s --format='%an' 6512138
```

```text
academy{@sk_th3_1nt3rn_4361f04c}
```

## Result

```text
academy{@sk_th3_1nt3rn_4361f04c}
```

## What We Learned

- `git blame` connects every line to a commit and an author.
- Commit metadata (name, email, date) is stored in the repository.
- "Who broke it?" is a normal Git question, and Git has a tool for it.
