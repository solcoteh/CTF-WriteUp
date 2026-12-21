# what's a net cat?

## Overview

This is an easy **General Skills** challenge from **picoCTF 2019**, made by *Sanjay C and Danny Tunitis*.

The challenge gives a host and a port. You connect with `nc` (netcat), and the server prints the flag. It is the simplest possible network challenge.

## Goal

Learn the basic use of netcat.

## Tools Used

| Tool | What it does |
| --- | --- |
| `nc` | Opens a TCP connection and shows what the server sends. |

## Important Concepts

- **TCP connection:** a two-way channel between your computer and a server.
- **Host and port:** the address of the service, like a street address and a door number.
- **netcat:** a small tool that connects, sends, and receives raw text.

## Step-by-Step Explanation

![The what's a net cat? challenge page](images/challenge-overview.png)

### Step 1: Read the address

```text
xebec.cylabacademy.net, port 11385
```

### Step 2: Connect

```bash
nc xebec.cylabacademy.net 11385
```

### Step 3: Read

```text
You're on your way to becoming the net cat master
academy{nEtCat_Mast3ry_5af3704e}
```

Then the server closes the connection. Press `Ctrl+C` if it stays open.

## Result

```text
academy{nEtCat_Mast3ry_5af3704e}
```

## What We Learned

- `nc host port` is the basic way to talk to a service.
- A "network challenge" can be as simple as reading a message.
- The same tool is used later for many interactive challenges.
