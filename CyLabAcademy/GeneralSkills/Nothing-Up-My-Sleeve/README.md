# Nothing Up My Sleeve

## Overview

This is a **General Skills** challenge from **picoCTF 2020 Mini-Competition**, made by *Q0h313th*.

The description says: "Let's check that your internet connection is working. This flag is 'in-the-clear', I promise!"

You download one file, `flag.txt`.

## Goal

Read the flag directly from the file.

## Tools Used

| Tool | What it does |
| --- | --- |
| A browser | Downloads the file. |
| `cat` | Prints the file contents. |

## Important Concepts

- **"In the clear":** not encrypted, not hidden, just readable data.
- **Plain sight:** sometimes the challenge is only about looking.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The Nothing Up My Sleeve challenge page](images/challenge-overview.png)

### Step 1: Download

Click `flag.txt` on the challenge page.

### Step 2: Read

```bash
cat flag.txt
```

```text
academy{c0ngr4ts_0n_y0ur_s4n1ty}
```

## Result

```text
academy{c0ngr4ts_0n_y0ur_s4n1ty}
```

## What We Learned

- Not every challenge is a puzzle. Some check basic steps.
- "In the clear" is a strong hint to just read the data.
- A sanity check is useful before you build a complex theory.
