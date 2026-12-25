# Big Zip

## Overview

This is an easy **General Skills** challenge made by *LT 'syreal' Jones*.

The handout is a ZIP archive with a lot of files inside. The flag is hidden in one of them. Opening thousands of files by hand is not practical.

## Goal

Unzip the archive and locate the flag efficiently.

## Tools Used

| Tool | What it does |
| --- | --- |
| `unzip` | Extracts the archive. |
| `grep -R` | Searches all files in a folder, including subfolders. |

## Important Concepts

- **ZIP archive:** one file that contains many files, usually compressed.
- **Recursive search:** searching a folder and every folder inside it.
- **`-r` (recursive):** the option that makes `grep` look everywhere.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The Big Zip challenge page](images/challenge-overview.png)

### Step 1: Download and extract

```bash
unzip big-zip-files.zip -d big-zip
```

The archive contains 9,090 entries.

### Step 2: Search everything

```bash
grep -R "academy{" big-zip
```

`-R` means "search every file under this folder". The pattern matches the flag shape.

### Step 3: Read the result

```text
big-zip/big-zip-files/folder_pmbymkjcya/folder_cawigcwvgv/folder_ltdayfmktr/folder_fnpfclfyee/whzxrpivpqld.txt:academy{gr3p_15_m4g1c_ef8790dc}
```

The path is long and random-looking on purpose. The flag is in a small text file deep inside.

## Result

```text
academy{gr3p_15_m4g1c_ef8790dc}
```

## What We Learned

- `grep -R` is the fastest way to search a whole extracted archive.
- Long random folder names are not a real protection.
- Extract archives into a separate folder so you can delete them later.
