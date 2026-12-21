# Magikarp Ground Mission

## Overview

This is an easy **General Skills** challenge from **picoCTF 2021**, made by *syreal*.

You log in to a container over SSH. The flag is split into three parts, and each part is in a different place. Small text files tell you where to go next.

## Goal

Practice moving around the filesystem (`cd`, `ls`, `cat`) and collect all parts of the flag.

## Tools Used

| Tool | What it does |
| --- | --- |
| `ssh` | Logs in to the challenge container. |
| `ls -la` | Lists files, including hidden ones. |
| `cat` | Reads the text files. |
| `cd` | Changes the current directory. |

## Important Concepts

- **Filesystem tree:** folders inside folders. `/` is the root.
- **Absolute path:** a path that starts at `/`, like `/home/ctf-player/drop-in`.
- **Relative path:** a path from where you are now, like `drop-in/instructions.txt`.
- **Home directory:** `~`, here `/home/ctf-player`.

## Step-by-Step Explanation

![The Magikarp Ground Mission challenge page](images/challenge-overview.png)

### Step 1: Log in

```bash
ssh -p <port> ctf-player@<host>
```

The password is shown on the challenge page.

### Step 2: Look at your home folder

```bash
ls -la
```

```text
3of3.flag.txt
drop-in
```

### Step 3: Read part 1 and the instructions

```bash
cat drop-in/1of3.flag.txt
cat drop-in/instructions-to-2of3.txt
```

```text
academy{xxsh_
Next, go to the root of all things, more succinctly `/`
```

### Step 4: Go to the root

```bash
cd /
ls -la
cat 2of3.flag.txt
cat instructions-to-3of3.txt
```

```text
0ut_0f_//4t3r_
Lastly, ctf-player, go home... more succinctly `~`
```

### Step 5: Go home and read part 3

```bash
cd ~
cat 3of3.flag.txt
```

```text
c7e922c8}
```

### Step 6: Join the parts

```text
academy{xxsh_  +  0ut_0f_//4t3r_  +  c7e922c8}
```

## Result

```text
academy{xxsh_0ut_0f_//4t3r_c7e922c8}
```

## What We Learned

- `cd /` goes to the root, and `cd ~` goes home.
- `ls -la` shows hidden files too.
- Instructions inside the challenge often guide the next step.
- A flag can be split across the filesystem.
