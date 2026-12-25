# Collaborative Development

## Overview

This is an easy **General Skills** challenge from **picoCTF 2024**, made by *Jeffery John*.

The repository has one main branch and three feature branches. A team worked on each part separately. Each branch adds one piece of the flag to `flag.py`.

## Goal

Combine the work from all branches.

## Tools Used

| Tool | What it does |
| --- | --- |
| `unzip` | Extracts the repository. |
| `git branch -a` | Lists all branches. |
| `git show <branch>:<file>` | Prints a file from a branch. |

## Important Concepts

- **Branch:** an independent line of work in the same repository.
- **Merge:** combining branches. Here you can also just read each branch.
- **Parallel work:** each person changes a different part.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The Collaborative Development challenge page](images/challenge-overview.png)

### Step 1: Extract and look at the branches

```bash
unzip challenge.zip -d collaborative
cd collaborative
git branch -a
```

```text
  feature/part-1
  feature/part-2
  feature/part-3
* main
```

### Step 2: Read `flag.py` on each branch

```bash
git show feature/part-1:flag.py
git show feature/part-2:flag.py
git show feature/part-3:flag.py
```

```text
print("Printing the flag...")
print("academy{t3@mw0rk_", end='')
```

```text
print("Printing the flag...")
print("m@k3s_th3_dr3@m_", end='')
```

```text
print("Printing the flag...")
print("w0rk_07f8061f}")
```

### Step 3: Join the pieces

```text
academy{t3@mw0rk_m@k3s_th3_dr3@m_w0rk_07f8061f}
```

## Result

```text
academy{t3@mw0rk_m@k3s_th3_dr3@m_w0rk_07f8061f}
```

## What We Learned

- A repository can hold many parallel versions of the same file.
- `git show branch:file` reads a file without switching branches.
- Teamwork works best when each person changes a separate part.
