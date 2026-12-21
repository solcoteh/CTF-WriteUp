# Password Profiler

## Overview

This is an easy **General Skills** challenge from **picoCTF 2026**, made by *Yahaya Meddy*.

A suspicious file was found. It does not contain the password, only its **SHA-1 hash**. You also get some personal details about the target. The task: build a custom password list from those details, then find the password whose hash matches.

The provided `check_password.py` tests each line of a wordlist:

```python
if hashlib.sha1(password.encode()).hexdigest() == target_hash:
    return password
```

and prints `academy{<password>}` when it finds a match.

## Goal

Learn how personal information becomes a weak password, and how a dictionary attack works.

## Tools Used

| Tool | What it does |
| --- | --- |
| `CUPP` | Generates password lists from personal data. |
| `python` + `hashlib` | Hashes each candidate and compares it with the target. |
| `sha1sum` | Shell alternative. |

## Important Concepts

- **OSINT:** collecting public information about a person or system.
- **Wordlist / dictionary attack:** trying a long list of likely passwords.
- **Hash:** a one-way fingerprint. You cannot reverse it, but you can hash guesses.
- **Why this works:** people build passwords from names and dates.

## Step-by-Step Explanation

![The Password Profiler challenge page](images/challenge-overview.png)

### Step 1: Read the personal data

```text
First Name: Alice
Surname: Johnson
Nickname: AJ
Birthdate: 15-07-1990
Partner's Name: Bob
Child's Name: Charlie
```

### Step 2: Generate a wordlist with CUPP

Install CUPP from its repository, then run:

```bash
python3 cupp.py -i
```

Answer the questions with the data above, for example:

```text
> First Name: alice
> Surname: johnson
> Nickname: aj
> Birthdate (DDMMYYYY): 15071990
> Partners) name: bob
> Child's name: charlie
> Do you want to add special chars at the end of words? Y/[N]: n
> Do you want to add some random numbers at the end of words? Y/[N]: n
> Leet mode? (i.e. leet = 1337) Y/[N]: n
```

CUPP writes a file such as `alice.txt` with thousands of combinations of names and dates.

### Step 3: Compare every candidate with the hash

```python
import hashlib
target = "3d92bc3071ba0fb04cf57eaabc3d23135dbce2d0"
for line in open("alice.txt", encoding="utf-8", errors="replace"):
    candidate = line.strip()
    if hashlib.sha1(candidate.encode()).hexdigest() == target:
        print("password:", candidate)
        break
```

```text
password: aliceaj7515
```

The password combines `alice`, the nickname `aj`, and the date pieces `75` and `15`.

### Step 4: Submit

```bash
python3 check_password.py
```

```text
Password found: academy{aliceaj7515}
```

## Result

```text
academy{aliceaj7515}
```

## What We Learned

- Personal information makes passwords much easier to guess.
- A hash is not a secret if the password is weak.
- CUPP automates the "human" part of a dictionary attack.
- Long, random passwords (or a password manager) defeat this attack.

## Defensive Note

Use a password manager and long random passwords. Never build passwords from names or birthdays.
