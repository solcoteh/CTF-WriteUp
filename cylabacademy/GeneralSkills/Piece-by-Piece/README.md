# Piece by Piece

## Overview

This is an easy **General Skills** challenge from **picoCTF 2026**, made by *Yahaya Meddy*.

You log in to a small Linux server over SSH. Your home folder holds several small files named `part_aa`, `part_ab`, and so on. Together they form one ZIP archive. The archive is password protected, and the password is in `instructions.txt`.

## Goal

Join the parts, extract the archive, and read the flag.

## Tools Used

| Tool | What it does |
| --- | --- |
| `ssh` | Opens a shell on the challenge server. |
| `cat` | Prints files and can join them. |
| `unzip` | Extracts ZIP archives. |

## Important Concepts

- **Split file:** one file cut into smaller pieces, often to make transfer easier.
- **Order matters:** `part_aa` must come before `part_ab`, and so on.
- **Redirection:** `command > file` sends the output into a new file.
- **Password-protected ZIP:** `unzip -P <password>` supplies the password.

## Step-by-Step Explanation

### Step 1: Open the challenge

![The Piece by Piece challenge page](images/challenge-overview.png)

Launch the instance. The page shows the SSH command, the user, the port, and a temporary password.

### Step 2: Log in

```bash
ssh -p <port> ctf-player@<host>
```

### Step 3: Look at the files

```bash
ls -la
cat instructions.txt
```

```text
-rw-r--r-- 1 ctf-player ctf-player 51 ... part_aa
-rw-r--r-- 1 ctf-player ctf-player 51 ... part_ab
-rw-r--r-- 1 ctf-player ctf-player 51 ... part_ac
-rw-r--r-- 1 ctf-player ctf-player 51 ... part_ad
-rw-r--r-- 1 ctf-player ctf-player 35 ... part_ae
```

The instructions say the parts are a ZIP file and the password is `supersecret`.

### Step 4: Combine the parts

The shell sorts the names `part_aa` ... `part_ae` in the right order:

```bash
cat part_aa part_ab part_ac part_ad part_ae > /tmp/combined.bin
```

You can also use a wildcard, because `*` expands alphabetically:

```bash
cat part_* > /tmp/combined.bin
```

### Step 5: Extract

```bash
unzip -P supersecret /tmp/combined.bin -d /tmp/out
cat /tmp/out/flag.txt
```

`-P` gives the password and `-d` chooses the output folder.

## Result

```text
academy{z1p_and_spl1t_f1l3s_4r3_fun_6af185ac}
```

## What We Learned

- Many small files can be one big file after concatenation.
- Wildcard order follows the sorted file names.
- `unzip -P` handles password-protected archives.
- Always check the instructions file first.
