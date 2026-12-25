# Tab, Tab, Attack

## Overview

This is an easy **General Skills** challenge from **picoCTF 2021**, made by *syreal*.

You get a ZIP file with folders inside folders inside folders. The names are long and strange. At the end there is one file. The flag is inside it.

## Goal

Practice navigating a deep directory tree and reading a file safely.

## Tools Used

| Tool | What it does |
| --- | --- |
| `unzip` | Extracts the archive. |
| `cd` + Tab completion | Moves through the folders quickly. |
| `strings` | Reads text from the final file without running it. |

## Important Concepts

- **Tab completion:** press Tab and the shell finishes the name for you.
- **Nested folders:** a folder can contain another folder, many times.
- **Static analysis:** the last file is an ELF program. We read it instead of running it.

## Step-by-Step Explanation

First, open the challenge page on CyLab Academy:

![The Tab, Tab, Attack challenge page](images/challenge-overview.png)

### Step 1: Extract

```bash
unzip Addadshashanammu.zip
```

### Step 2: Walk to the end

Start with `cd Addadshashanammu/` and press Tab after each part:

```text
Addadshashanammu/Almurbalarammi/Ashalmimilkala/Assurnabitashpi/Maelkashishi/Onnissiralis/Ularradallaku/
```

These are names of ancient Mesopotamian places. They are just folder names.

### Step 3: Read the final file

```bash
strings fang-of-haynekhtnamet | grep academy
```

```text
academy{l3v3l_up!_t4k3_4_r35t!_adcce559}
```

The flag is also visible in the matching C source file.

## Result

```text
academy{l3v3l_up!_t4k3_4_r35t!_adcce559}
```

## What We Learned

- Tab completion saves a lot of typing and avoids mistakes.
- Long paths are not hidden data, just folders.
- Read an unknown program with `strings` before you think about running it.
