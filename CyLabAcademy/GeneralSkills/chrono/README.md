# chrono

## Overview

This is a **General Skills** challenge from **picoCTF 2023**, made by *Mubarak Mikail*.

You log in to a Linux server over SSH. The description asks: "How to automate tasks to run at intervals on linux servers?" The answer is `cron`, the classic Linux scheduler.

## Goal

Learn where scheduled tasks live and find the flag in the configuration.

## Tools Used

| Tool | What it does |
| --- | --- |
| `ssh` | Logs in to the server. |
| `crontab -l` | Shows the current user's scheduled jobs. |
| `cat /etc/crontab` | Shows the system-wide schedule. |

## Important Concepts

- **cron:** a service that runs commands at fixed times.
- **crontab:** the table of jobs. Each line has five time fields and a command.
- **System files:** `/etc/crontab`, `/etc/cron.d/`, `/etc/cron.daily/` and similar folders.

A crontab line looks like this:

```text
# minute hour day month weekday user command
30 3 * * 0 root /usr/bin/example
```

## Step-by-Step Explanation

![The chrono challenge page](images/challenge-overview.png)

### Step 1: Log in

```bash
ssh -p <port> picoplayer@<host>
```

### Step 2: Check the user crontab

```bash
crontab -l
```

```text
no crontab for picoplayer
```

### Step 3: Check the system schedule

```bash
cat /etc/crontab
```

```text
# academy{Sch3DUL7NG_T45K3_L1NUX_9cb6bf86}
...
```

The first line is a comment, and it contains the flag.

### Step 4: Look at the cron folders too

```bash
ls -la /etc/cron.d /etc/cron.daily /etc/cron.hourly
```

These folders hold more scheduled scripts. Reading configuration files is often enough; the jobs themselves may need root to run.

## Result

```text
academy{Sch3DUL7NG_T45K3_L1NUX_9cb6bf86}
```

## What We Learned

- `cron` runs tasks at intervals.
- `crontab -l` shows only your own jobs; system jobs are in `/etc/crontab` and `/etc/cron.*`.
- Configuration files often contain comments with useful information.
