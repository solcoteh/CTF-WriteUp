# Special

## Overview

This is a **Medium General Skills** challenge from **picoCTF 2023**, made by *LT 'syreal' Jones*.

After logging in, you do not get a normal shell. You get "Special", the "Spell Checked Interface for Affecting Linux". Every command is spell-checked and the first letter is capitalized.

The trick is to make a command that still works after this "correction".

## Goal

Understand the filter, then get a working command through it.

## Tools Used

| Tool | What it does |
| --- | --- |
| `ssh` | Connects to the challenge. |
| Redirection (`<`, `2>&1`) | Runs a command that is not the first word. |
| `cat` | Reads files. |

## Important Concepts

- **Input filter:** a program that changes or rejects what you type.
- **Autocorrect:** the interface replaces many words with "corrected" English words.
- **Capitalization:** `ls` becomes `Ls`, which is not a command.
- **Shell grammar:** a redirection can come before the command: `2>&1 cat file`.

## Step-by-Step Explanation

![The Special challenge page](images/challenge-overview.png)

### Step 1: Try the obvious things

```text
ls                      -> Ls: not found
/bin/ls                 -> Absolutely not paths like that, please!
''ls -la                -> I'll la        (autocorrected)
```

Two rules are already visible: absolute paths are rejected, and the first word is capitalized.

### Step 2: Read the filter itself

The redirection trick `<file command` runs `command` with `file` as input. Since the command is no longer the first word, it is not capitalized. Using a relative path:

```text
<../../usr/local/Special.py cat
```

This printed the source of the filter. The important part:

```python
if cmd == 'exit':
    break
elif 'sh' in cmd:
    print('Why go back to an inferior shell?')
    continue
elif cmd[0] == '/':
    print('Absolutely not paths like that, please!')
    continue

# Spellcheck every word, then capitalize the first letter
for word in cmd.split():
    fixed_word = spell.correction(word) or word
...
os.system(fixed_cmd)
```

So:

- any command that contains the letters `sh` is rejected;
- only the **first character** must not be `/`;
- each word is autocorrected;
- only the first character is uppercased.

### Step 3: Start with a symbol

If the first word is a redirection like `2>&1`, the first character is a digit, so nothing is capitalized, and the next word (`cat`) stays lowercase:

```text
2>&1 cat /challenge/*
```

The `2>&1` sends error output to the same place as normal output, and `cat` runs normally.

### Step 4: Read the result

The `/challenge` folder contains the setup data. Among other things it printed:

```json
{"flag": "academy{5p311ch3ck_15_7h3_w0r57_c78cfa94}", ...}
```

The flag is in the JSON. (The same file also contains the temporary instance password, which is not published here.)

## Result

```text
academy{5p311ch3ck_15_7h3_w0r57_c78cfa94}
```

## What We Learned

- Read a filter before fighting it. The source tells you exactly which checks exist.
- Shell grammar matters: the first word is not always the command.
- Naive filters ("block the letter sequence sh") are easy to avoid.
- Never trust a blacklist for security.

## Defensive Note

Do not build security on word blacklists or "correction" layers. Use a real allowlist, a restricted shell designed for this purpose, and least privilege.
