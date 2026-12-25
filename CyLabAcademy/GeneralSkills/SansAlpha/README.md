# SansAlpha

## Overview

This is a **Medium General Skills** challenge from **picoCTF 2024**, made by *syreal*.

The description says: "The Multiverse is within your grasp! Unfortunately, the server that contains the secrets of the multiverse is in a universe where keyboards only have numbers and (most) symbols."

The SSH shell rejects letters in typed input, so normal commands cannot be typed.

## Goal

Read the flag file using only numbers, symbols, and shell expansions.

## Tools Used

| Tool | What it does |
| --- | --- |
| `ssh` and `python` + `paramiko` | Connect to the challenge shell and send commands without a normal keyboard. |
| Bash globbing (`?`, `*`) | Build command and file paths without typing letters. |
| `base32` | Encode the flag file so the shell prints it. |

## Important Concepts

- **Shell globbing:** `?` matches one character and `*` matches many. So `/???/???/????32` can expand to `/usr/bin/base32` without typing letters.
- **Redirection:** `< file` sends a file to a command's standard input.
- **Input filtering is not a security boundary:** if the shell still runs commands, globbing can often bypass character filters.

## Step-by-Step Explanation

![The SansAlpha challenge page](images/challenge-overview.png)

### 1. Connect to the challenge

The instance page shows the SSH command and password, for example:

```bash
ssh -p 17138 ctf-player@xebec.cylabacademy.net
```

The password is shown on the challenge page (`647e170e` in this instance).

### 2. Find the flag file with globs

The current directory contains a directory named `blargh` with `flag.txt` inside. We can find it with glob patterns:

```text
./??????/*        -> tries ./blargh/flag.txt
```

Trying to execute it directly fails with permission denied. But the file is readable, and `.` (the `source` builtin) can read it:

```text
$(< ./??????/????????)
```

The content starts with `return`, which is why sourcing/executing it showed a `return` error instead of printing the flag.

### 3. Use `base32` with a globbed path

Typing letters is blocked, but `/???/???/????32` expands to `/usr/bin/base32`. Send the flag file on standard input:

```text
/???/???/????32 < ./??????/???????? 
```

The shell prints Base32 output:

```text
OJSXI5LSNYQDAIDBMNQWIZLNPF5TO2BRGVPW25JRG4YXMM3SGUZV6MJVL5WTIZDOGM2TKXZQMFRGGZBWGRRH2===
```

Decode it locally:

```bash
echo 'OJSXI5LSNYQDAIDBMNQWIZLNPF5TO2BRGVPW25JRG4YXMM3SGUZV6MJVL5WTIZDOGM2TKXZQMFRGGZBWGRRH2===' | base32 -d
```

Output:

```text
return 0 academy{7h15_mu171v3r53_15_m4dn355_0abcd64b}
```

## Result

```text
academy{7h15_mu171v3r53_15_m4dn355_0abcd64b}
```

## What We Learned

- Shell globbing can produce command names and paths without typing letters.
- Redirection (`<`) and pipes let a command read a file without naming it directly.
- Blocking letters in input is not enough to stop a shell from running commands.
