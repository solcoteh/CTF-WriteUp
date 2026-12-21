# YaraRules0x100

## Overview

This is a **Medium General Skills** challenge from **picoCTF 2025**, made by *Nandan Desai and syreal*.

You are a threat-intelligence analyst. A suspicious Windows executable was found. It has no matching signatures. Your job is to write YARA rules that describe it, so the same malware is detected next time.

A suspicious file is provided in `suspicious.zip` (password `picoctf`), and an instance is used to check the rules.

## Goal

Learn to write YARA rules from static malware indicators.

## Tools Used

| Tool | What it does |
| --- | --- |
| `unzip` | Extracts the sample with the password. |
| `strings`, `objdump` | Look at the file without running it. |
| `yara` / `yara-python` | Tests your rules. |

## Important Concepts

- **YARA rule:** a pattern description with a `strings` section and a `condition`.
- **Indicator:** a unique string, import, section name or byte pattern.
- **False positive:** a rule that matches innocent files too.
- **Never run the sample:** analyze it statically only.

## Step-by-Step Explanation

![The YaraRules0x100 challenge page](images/challenge-overview.png)

A safe approach:

1. Download and unzip the sample with the password `picoctf`.
2. Identify the file type: `file sample.exe` (or read the PE header).
3. Extract strings: `strings -n 6 sample.exe`.
4. Look for unique things: URLs, registry keys, error messages, unusual imports, section names.
5. Write a rule:

```yara
rule suspicious_sample {
    meta:
        author = "analyst"
    strings:
        $s1 = "some unique string" ascii wide
        $s2 = { 4D 5A 90 00 }
    condition:
        uint16(0) == 0x5A4D and 2 of them
}
```

6. Test it with `yara myrule.yar sample.exe`.

## Status

**Not solved.** No flag was recovered. The sample was not analysed in this session, and the instance that validates the rules was not launched.

## What We Learned

- YARA rules turn static indicators into reusable detection.
- Unique strings and byte patterns are the core of a rule.
- A good rule matches the malware and not normal software.

## Notes for the Next Attempt

- Analyze the sample in an isolated environment.
- Keep the rule specific: too many generic strings cause false positives.
