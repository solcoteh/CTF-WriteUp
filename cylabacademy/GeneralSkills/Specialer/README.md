# Specialer

## Overview

This is a **Medium General Skills** challenge from **picoCTF 2023**, made by *LT 'syreal' Jones, et al.*.

You log in to a shell where almost no commands exist. `ls` and `cat` say "command not found". But the shell itself is still `bash`, and bash has many **built-ins** that do not need any external program.

## Goal

Read the flag using only shell built-ins.

## Tools Used

| Tool | What it does |
| --- | --- |
| `ssh` | Connects to the challenge. |
| `echo` | Bash built-in: prints text and expands patterns. |
| `$(<file)` | Bash command substitution with input redirection: reads a file. |

## Important Concepts

- **PATH:** the list of folders where the shell looks for commands. If it is empty or restricted, external commands disappear.
- **Built-in:** a command implemented inside bash itself, such as `echo`, `cd`, `printf`, `read`, `mapfile`.
- **Globbing:** `*` expands to matching file names before the command runs.
- **`$(<file)`:** a bash shortcut for `$(cat file)` that uses only the shell.

## Step-by-Step Explanation

![The Specialer challenge page](images/challenge-overview.png)

### Step 1: Log in and test

```bash
ssh -p <port> ctf-player@<host>
```

```text
$ ls
-bash: ls: command not found
$ cat flag.txt
-bash: cat: command not found
$ echo hello
hello
```

`echo` works because it is a built-in.

### Step 2: List files with globbing

```bash
echo *
```

```text
abra ala sim
```

`*` expands to the three folders.

### Step 3: Explore deeper

```bash
echo abra/*
echo ala/*
echo sim/*
```

```text
abra/cadabra.txt abra/cadaniel.txt
ala/kazam.txt ala/mode.txt
sim/city.txt sim/salabim.txt
```

### Step 4: Read files without `cat`

```bash
echo "$(<ala/kazam.txt)"
```

```text
return 0 academy{y0u_d0n7_4ppr3c1473_wh47_w3r3_d01ng_h3r3_f7316569}
```

`<ala/kazam.txt` redirects the file into the substitution, and `echo` prints the contents.

Other files contain jokes and wizard lines, not the flag.

## Result

```text
academy{y0u_d0n7_4ppr3c1473_wh47_w3r3_d01ng_h3r3_f7316569}
```

## What We Learned

- A restricted `PATH` is not a restricted shell. Bash built-ins remain.
- Globbing and command substitution are powerful on their own.
- `$(<file)` reads a file without any external program.
- Real sandboxes must restrict the shell features, not only the commands.

## Defensive Note

For a real restricted shell, use `rbash`, disable globbing and command substitution, and run the user in a container with a minimal filesystem.
