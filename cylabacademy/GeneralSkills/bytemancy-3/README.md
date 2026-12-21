# bytemancy 3

## Overview

This is a **General Skills** challenge from **picoCTF 2026**, made by *LT 'syreal' Jones*.

The server hides four procedures inside a compiled ELF binary called `spellbook`. Each round it names three of them, and you must send each procedure's **raw 4-byte address** in **little-endian** order. Three correct rounds unlock the flag.

## Goal

Learn to read symbols from a binary and send addresses as bytes.

## Tools Used

| Tool | What it does |
| --- | --- |
| `readelf` / `objdump` / `nm` | Show the symbol table of an ELF file. |
| `python` | Packs the address into bytes and talks to the server. |
| `nc` | Alternative connection tool. |

## Important Concepts

- **ELF symbol table:** names of functions and their addresses.
- **Little-endian:** the lowest byte is written first. `0x08049156` becomes `56 91 04 08`.
- **`struct.pack("<I", address)`:** Python way to make those four bytes.
- **Raw bytes vs text:** the server reads exactly four bytes, not the text `08049156`.

## Step-by-Step Explanation

![The bytemancy 3 challenge page](images/challenge-overview.png)

### Step 1: Download the files

The page links `app.py` and the `spellbook` binary.

### Step 2: Read the symbols

```bash
readelf -s spellbook | grep -E 'ember_sigil|glyph_conflux|astral_spark|binding_word'
```

```text
25: 08049156 32 FUNC GLOBAL DEFAULT 13 ember_sigil
30: 08049176 35 FUNC GLOBAL DEFAULT 13 glyph_conflux
35: 080491b7 45 FUNC GLOBAL DEFAULT 13 binding_word
39: 08049199 30 FUNC GLOBAL DEFAULT 13 astral_spark
```

### Step 3: Pack the addresses

```python
import struct
addresses = {
    "ember_sigil": 0x08049156,
    "glyph_conflux": 0x08049176,
    "astral_spark": 0x08049199,
    "binding_word": 0x080491B7,
}
print({k: struct.pack("<I", v).hex() for k, v in addresses.items()})
```

```text
ember_sigil: 56910408
glyph_conflux: 76910408
astral_spark: 99910408
binding_word: b7910408
```

### Step 4: Play the rounds

```python
import re, socket, struct
s = socket.create_connection(("xebec.cylabacademy.net", 10867))
buf = ""
while True:
    while "==> " not in buf:
        buf += s.recv(4096).decode()
    block, buf = buf.split("==> ", 1)
    name = re.search(r"procedure '(\\w+)'", block).group(1)
    s.sendall(struct.pack("<I", addresses[name]))
```

Sample run:

```text
[1/3] Send the 4-byte little-endian address for procedure 'ember_sigil'.
[2/3] Send the 4-byte little-endian address for procedure 'binding_word'.
[3/3] Send the 4-byte little-endian address for procedure 'glyph_conflux'.
academy{0bjdump_m4g1c_c79394e0}
```

## Result

```text
academy{0bjdump_m4g1c_c79394e0}
```

## What We Learned

- `readelf -s`, `nm` and `objdump -t` list function addresses in an ELF.
- Memory addresses are sent as bytes, not as hex text.
- Little-endian order reverses the usual written order of the bytes.
