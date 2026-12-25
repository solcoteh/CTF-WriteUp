# First Find

## Overview

This is an easy **General Skills** challenge made by *LT 'syreal' Jones*.

The handout is a ZIP archive with many folders and files. One file is named `uber-secret.txt`. Your job is to find it.

## Goal

Practice moving through a folder tree and locating one file by name.

## Tools Used

| Tool | What it does |
| --- | --- |
| `unzip` | Extracts the archive. |
| `find` | Searches for files and folders by name. |

## Important Concepts

- **Directory tree:** a folder can contain files and more folders.
- **`find`:** a command that walks a tree and prints paths that match a rule.
- **Hidden folders:** names that start with a dot (like `.secret`) are normally hidden in listings.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The First Find challenge page](images/challenge-overview.png)

### Step 1: Download and extract

```bash
unzip files.zip -d first-find
```

### Step 2: Search for the file by name

```bash
find first-find -name uber-secret.txt
```

Output:

```text
first-find/files/adequate_books/more_books/.secret/deeper_secrets/deepest_secrets/uber-secret.txt
```

### Step 3: Read it

```bash
cat first-find/files/adequate_books/more_books/.secret/deeper_secrets/deepest_secrets/uber-secret.txt
```

```text
academy{f1nd_15_f457_ab443fd1}
```

## Result

```text
academy{f1nd_15_f457_ab443fd1}
```

## What We Learned

- `find -name` is the right tool for one named file in a big tree.
- Hidden folders (`.secret`) are still normal folders.
- Deep paths are not a security measure.
