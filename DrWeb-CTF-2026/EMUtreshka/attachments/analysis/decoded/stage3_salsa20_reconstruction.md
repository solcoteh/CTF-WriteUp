# Stage 3 — SPARC Salsa20 state reconstruction

The executable is an ELF64, big-endian SPARC V9 binary.

## Argument validation

The program expects two user arguments after the executable name:

- decimal integer `20234` (`0x4F0A`)
- 16-byte string `sparkling-water!`

It extracts the high and low bytes of the integer (`0x4F`, `0x0A`) and XORs them alternately with the 16 password bytes. The result is:

```text
3c 7a 2e 78 24 66 26 64 28 27 38 6b 3b 6f 3d 2b
```

ASCII:

```text
<z.x$f&d('8k;o=+
```

This matches the 16-byte check string in `.rodata` at file offset `0x29B0`.

## Salsa20 state

The SPARC routine builds a 16-word Salsa state. The hard-coded 32-byte key is assembled from four 64-bit constants in `main`:

```text
474b44744c6b3572
53726255744c3052
7173646132656e39
6c7779534d53446e
```

As bytes/ASCII:

```text
GKDtLk5rSrbUtL0Rqsda2en9lwySMSDn
```

The 16-byte custom constant input is the supplied password:

```text
sparkling-water!
```

The state uses the normal Salsa20 positions:

- words 0, 5, 10, 15: four little-endian words from the 16-byte custom constant
- words 1–4 and 11–14: eight little-endian words from the 32-byte key
- words 6–7: zero
- words 8–9: zero for the first block

The round function is the Salsa20 quarter-round sequence with rotations 7, 9, 13 and 18, executed as ten double-rounds (20 rounds). The resulting 64-byte block is serialized little-endian and XORed with the 64-byte ciphertext at file offset `0x29E0`.

Recovered plaintext:

```text
I swear I could run it... https://drw.sh/mrwqcg ./x 91738264 ??
```

The binary data contains a trailing NUL byte. The displayed spaces separate the three textual parts; they are part of the recovered byte stream.
