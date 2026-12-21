# Super SSH

## Overview

This is an easy **General Skills** challenge from **picoCTF 2024**, made by *Jeffery John*.

You must connect to a remote machine with SSH and read the flag. The challenge page gives the host, the port, the user and a temporary password.

## Goal

Learn how to open an SSH session and run a command on a remote machine.

## Tools Used

| Tool | What it does |
| --- | --- |
| `ssh` | Opens a secure shell on another computer. |

## Important Concepts

- **SSH (Secure Shell):** an encrypted connection to another machine.
- **Host and port:** the server address and the network port of the SSH service.
- **Fingerprint:** a short identity for the server's key. Accept it only if you trust the server.
- **Remote shell:** after login, your commands run on the remote machine.

## Step-by-Step Explanation

![The Super SSH challenge page](images/challenge-overview.png)

### Step 1: Read the connection details

The page shows something like:

```text
ssh as ctf-player to chatelaine.cylabacademy.net at port 34739
password: <shown on the page>
```

### Step 2: Connect

```bash
ssh -p <port> ctf-player@<host>
```

- `-p` sets the port.
- `user@host` sets the login name and the server.

Type the password when asked. The first time, SSH shows a fingerprint and asks `yes/no`. Type `yes` if you trust the challenge server.

### Step 3: Read the flag

The server prints a welcome message with the flag. If it does not, run:

```bash
ls -la
cat flag.txt
```

## Result

```text
academy{s3cur3_c0nn3ct10n_eb2040c5}
```

## What We Learned

- `ssh -p port user@host` is the basic SSH command.
- The password is never typed into a file; you enter it interactively.
- The first connection asks you to accept the server fingerprint.
- After login, everything you type runs on the remote machine.
