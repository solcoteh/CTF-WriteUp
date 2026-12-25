# 1_wanna_b3_a_r0ck5tar

## Overview

This is a **Medium General Skills** challenge from **picoCTF 2019**, made by *Alex Bushkin*.

Like `mus1c`, the handout is a Rockstar program written as song lyrics. This one also **listens** for input (`Listen to the music`) and uses `If` blocks, so it needs an interpreter that supports input.

## Goal

Run the Rockstar program with the right input and read the flag.

## Tools Used

| Tool | What it does |
| --- | --- |
| A Rockstar interpreter | Executes the lyrics. |
| `python` | Converts numbers to text if needed. |

## Important Concepts

- **Rockstar input:** `Listen to X` reads a value from the user.
- **Conditionals:** `If X is Y` runs a block.
- **Poetic strings and numbers:** words are values and numbers at the same time.

## Step-by-Step Explanation

![The 1_wanna_b3_a_r0ck5tar challenge page](images/challenge-overview.png)

### What was tried

The same interpreters as for `mus1c` were tested. Most Rockstar implementations either crash on this code or do not support `Listen` at all (the Python interpreter says so in its own limitations list).

The lyrics include:

```text
Listen to the music
If the music is a guitar
Say "Keep on rocking!"
```

## Status

**Not solved.** No flag was recovered. A working Rockstar interpreter with input support was not available in this environment.

## What We Learned

- The same language can be "easy" to read and hard to execute.
- Input and conditionals make an interpreter much more complex.
- Tooling availability is a real part of a challenge.

## Notes for the Next Attempt

- Use satriani (the reference Go implementation) or Starship (.NET).
- Try inputs like `guitar` at the `Listen` prompt.
