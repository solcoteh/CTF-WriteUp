# Binary Search

## Overview

This is an easy **General Skills** challenge from **picoCTF 2024**, made by *Jeffery John*.

You connect to a guessing game. It picks a number between 1 and 1000. You have 10 guesses. After each guess it says `Higher!` or `Lower!`. With the right strategy, 10 guesses are always enough.

The downloaded `challenge.zip` contains the game script (`guessing_game.sh`), so you can read the rules before playing.

## Goal

Learn the binary search algorithm and automate an interactive program.

## Tools Used

| Tool | What it does |
| --- | --- |
| `ssh` | Connects to the game. |
| `python` | Plays the game automatically. |
| `bash` | The language of the game script. |

## Important Concepts

- **Linear search:** try 1, 2, 3, ... - too slow (up to 1000 guesses).
- **Binary search:** guess the middle. Each answer removes half of the remaining numbers.
- **Why 10 guesses:** 2^10 = 1024, which is more than 1000. Every guess can at least halve the range.

Example:

```text
range 1..1000, guess 500 -> Higher -> range 501..1000
range 501..1000, guess 750 -> Lower -> range 501..749
...
```

## Step-by-Step Explanation

![The Binary Search challenge page](images/challenge-overview.png)

### Step 1: Read the game script

```bash
unzip challenge.zip
cat home/ctf-player/drop-in/guessing_game.sh
```

The important part:

```bash
target=$(( (RANDOM % 1000) + 1 ))
read -p "Enter your guess: " guess
if (( guess < target )); then echo "Higher! Try again."
elif (( guess > target )); then echo "Lower! Try again."
else echo "Here's your flag: $flag"
```

### Step 2: Connect

```bash
ssh -p <port> ctf-player@<host>
```

The game starts immediately.

### Step 3: Play with binary search

Keep two numbers, `low` and `high`, and always guess the middle:

```python
low, high = 1, 1000
while True:
    guess = (low + high) // 2
    print(guess)
    reply = input()          # Higher! / Lower! / flag
    if "Higher" in reply:
        low = guess + 1
    elif "Lower" in reply:
        high = guess - 1
    else:
        break
```

### Step 4: Automate it over SSH

```python
import subprocess
cmd = ["sshpass", "-p", "<password>", "ssh", "-p", "<port>", "ctf-player@<host>"]
proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, bufsize=0)
low, high = 1, 1000
while True:
    guess = (low + high) // 2
    proc.stdin.write(f"{guess}\\n".encode()); proc.stdin.flush()
    line = proc.stdout.readline().decode()
    if "Higher" in line: low = guess + 1
    elif "Lower" in line: high = guess - 1
    elif "academy{" in line: print(line); break
```

A sample run:

```text
guess 500: Higher! Try again.  (range 501-1000)
guess 750: Lower! Try again.   (range 501-749)
guess 625: Lower! Try again.   (range 501-624)
...
guess 558: Higher! Try again.  (range 559-561)
Congratulations! You guessed the correct number: 560
Here's your flag: academy{g00d_gu355_8d52ff5b}
```

### A small detail in the script

Bash treats `08` as an **octal** number, and `8` is not a valid octal digit. The script writes `guess=$((10#$guess))` to force base 10. Without it, a guess like `08` would confuse the comparisons.

## Result

```text
academy{g00d_gu355_8d52ff5b}
```

## What We Learned

- Binary search finds one item among 1000 in at most 10 steps.
- Halving the range is the key idea, and it works for logs, sorted lists and debugging (`git bisect`).
- Interactive programs can be automated with pipes.
