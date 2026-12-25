# Undo

## Overview

This is an easy **General Skills** challenge from **picoCTF 2026**, made by *Yahaya Meddy*.

You connect to a small service. It shows a transformed flag and a hint. You must type the Linux command that reverses the last transformation. Then it shows the next step. The flag was transformed several times, one on top of another.

## Goal

Practice recognizing common text transformations and undoing them with standard Linux commands.

## Tools Used

| Tool | What it does |
| --- | --- |
| `nc` | Connects to the challenge service. |
| `base64` | Encodes and decodes Base64. |
| `rev` | Reverses the characters of each line. |
| `tr` | Replaces characters. |
| `sed` | Another way to replace text. |

## Important Concepts

- **Layer:** each transformation hides the result of the previous one.
- **Inverse operation:** the command that undoes a transformation (`base64 -d` undoes `base64`).
- **ROT13:** moves each letter 13 places; applying it twice returns the original.
- **Transformation order:** to undo a chain, you reverse the steps from last to first.

## Step-by-Step Explanation

### Step 1: Open the challenge

![The Undo challenge page](images/challenge-overview.png)

Launch the instance and connect:

```bash
nc chatelaine.cylabacademy.net <port>
```

### Step 2: Step 1 - Base64

```text
Current flag: KTQ4czA3M3M4LWZhMDFnQHplMHNmYTRlRy1nazNnLXRhMWZlcmlyRShsenJxbnBu
Hint: Base64 encoded the string.
```

Type:

```text
base64 -d
```

### Step 3: Step 2 - Reverse

```text
Hint: Reversed the text.
```

```text
rev
```

### Step 4: Step 3 - Dashes to underscores

```text
Hint: Replaced underscores with dashes.
```

```text
tr '-' '_'
```

### Step 5: Step 4 - Parentheses to braces

```text
Hint: Replaced curly braces with parentheses.
```

```text
tr '()' '{}'
```

### Step 6: Step 5 - ROT13

```text
Hint: Applied ROT13 to letters.
```

```text
tr 'A-Za-z' 'N-ZA-Mn-za-m'
```

### Full command sequence

```text
1. base64 -d
2. rev
3. tr '-' '_'
4. tr '()' '{}'
5. tr 'A-Za-z' 'N-ZA-Mn-za-m'
```

## Result

```text
academy{Revers1ng_t3xt_Tr4nsf0rm@t10ns_8f370f84}
```

## What We Learned

- Most "encodings" in CTFs are standard tools with standard inverses.
- A chain is undone one layer at a time.
- `tr` is a quick way to swap character sets.
- Reading the hint carefully tells you exactly which layer comes next.
