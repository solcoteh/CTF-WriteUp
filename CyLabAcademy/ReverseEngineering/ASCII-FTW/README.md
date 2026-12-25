# ASCII FTW

## Overview

- **Category:** Reverse Engineering
- **Difficulty:** Easy
- **Author:** Abhishek Agarwal

## Description

> This program has constructed the flag using hex ascii values. Identify the flag text by disassembling the program.

Download: `asciiftw` (ELF64).

## Solution

Download and inspect the binary:

```bash
curl -sS -o asciiftw "https://challenge-files.cylabacademy.net/library/1f9ccb30f15b0d3c8f20388a8e187101cfc688bb04ca9437e4ad695920f91f64/asciiftw"
file asciiftw
```

Output:

```text
asciiftw: ELF 64-bit LSB pie executable, x86-64 ... dynamically linked ... not stripped
```

Disassemble `main`:

```bash
objdump -d -M intel asciiftw | sed -n '/<main>:/,/^$/p'
```

The flag is built byte-by-byte on the stack with `mov BYTE PTR [rbp-...], 0x..` instructions:

```asm
mov    BYTE PTR [rbp-0x30],0x61   ; a
mov    BYTE PTR [rbp-0x2f],0x63   ; c
mov    BYTE PTR [rbp-0x2e],0x61   ; a
mov    BYTE PTR [rbp-0x2d],0x64   ; d
mov    BYTE PTR [rbp-0x2c],0x65   ; e
mov    BYTE PTR [rbp-0x2b],0x6d   ; m
mov    BYTE PTR [rbp-0x2a],0x79   ; y
mov    BYTE PTR [rbp-0x29],0x7b   ; {
...
mov    BYTE PTR [rbp-0x12],0x7d   ; }
```

Converting the hex bytes to ASCII gives the flag.

## Flag

```text
academy{ASCII_IS_EASY_069C4772}
```

## What We Learned

- `objdump -d -M intel` is a fast way to inspect small non-stripped binaries.
- ASCII values in immediates can be converted directly to characters.
- Not every RE challenge needs a debugger; static disassembly is often enough.
