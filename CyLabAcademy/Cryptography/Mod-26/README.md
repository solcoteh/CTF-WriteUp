# Mod 26

## Overview

- **Category:** Cryptography
- **Difficulty:** Easy
- **Event:** picoCTF 2021
- **Author:** Pandu

## Description

> Cryptography can be easy, do you know what ROT13 is?

The challenge provides `values.txt`.

## Solution

Download the file:

```bash
curl -sS -O https://challenge-files.cylabacademy.net/library/f3d35996f9541b57c61263b98a9520596dbb45867d87d5f079d883b76348c5d8/values.txt
cat values.txt
```

Contents:

```text
npnqrzl{arkg_gvzr_V'yy_gel_2_ebhaqf_bs_ebg13_p2qo75po}
```

The text is ROT13 (`A-Z/a-z` shifted by 13). Decode it with `tr`:

```bash
cat values.txt | tr 'A-Za-z' 'N-ZA-Mn-za-m'
```

Output:

```text
academy{next_time_I'll_try_2_rounds_of_rot13_c2db75cb}
```

## Flag

```text
academy{next_time_I'll_try_2_rounds_of_rot13_c2db75cb}
```

## What We Learned

- ROT13 is a simple substitution cipher (shift by 13) and is its own inverse.
- `tr 'A-Za-z' 'N-ZA-Mn-za-m'` is a quick way to ROT13 text on the command line.
