# MY GIT

## Overview

This is an easy **General Skills** challenge from **picoCTF 2026**, made by *Darkraicg492*.

You get access to a private Git server. The challenge page shows a `git clone` command and a temporary password. Inside the repository, a `README.md` explains the "house rules":

> If you want the flag, make sure to push the flag!
> Only flag.txt pushed by `root:root@academy` will be updated with the flag.

So the server gives the flag only if you push a file named `flag.txt` with the identity `root` / `root@academy`.

## Goal

Learn how Git records an author identity, and see why a server must not trust it blindly.

## Tools Used

| Tool | What it does |
| --- | --- |
| `git clone` | Copies the repository from the server. |
| `git config` | Sets the author name and email for new commits. |
| `git push` | Sends your commits to the server. |

## Important Concepts

- **Git identity:** `user.name` and `user.email` are just text stored in each commit. They are chosen by the person who makes the commit.
- **Authentication vs identity:** the SSH key or password proves *who can connect*. The commit author text proves nothing.
- **Server hook:** a script on the server that runs on push and can accept, reject or react to the commit.

## Step-by-Step Explanation

### Step 1: Open the challenge

![The MY GIT challenge page](images/challenge-overview.png)

Launch the instance. The page shows something like:

```text
git clone ssh://git@chatelaine.cylabacademy.net:<port>/git/challenge.git
```

Use the temporary password from the page when Git asks for it.

### Step 2: Clone

```bash
git clone ssh://git@chatelaine.cylabacademy.net:<port>/git/challenge.git mygit
cd mygit
cat README.md
```

### Step 3: Read the rules

The README says the flag is only added for `flag.txt` pushed by `root:root@academy`.

### Step 4: Make the commit with that identity

```bash
git config user.name root
git config user.email root@academy
echo hello > flag.txt
git add flag.txt
git commit -m "push the flag"
```

### Step 5: Push

```bash
git push origin HEAD
```

The server hook checks the author of the commit and replies:

```text
remote: Author matched and flag.txt found in commit...
remote: Congratulations! You have successfully impersonated the root user
remote: Here's your flag: academy{1mp3rs0n4t4_g17_345y_848d6f9d}
```

## Result

```text
academy{1mp3rs0n4t4_g17_345y_848d6f9d}
```

## What We Learned

- A Git author name is metadata, not proof of identity.
- Servers should authenticate the pusher (keys, tokens) and never trust `user.name`.
- Signed commits and protected branches are real defenses; a plain author string is not.
- Reading a repository's README often tells you exactly what the challenge expects.
