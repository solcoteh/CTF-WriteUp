# Unbeatable

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering — Commodore 64 / 6502 assembly (analytical) |
| Difficulty | Not Specified |

> **Where this comes from.** The source package says the challenge was from the Dr.Web CTF 2026 (1405) event. The `DrWeb2024{...}` wrapper is just the flag format. It does not show the event year. The category and difficulty come from our analysis. See the [event README](../README.md).

## Challenge Description

The challenge archive is `Unbeatable.zip`. Its password is `drweb`. The source package has no separate written prompt. The challenge is one Commodore 64 program file, `unbeatable.prg` (24,652 bytes).

The program is a password checker for the C64, a Commodore 64 computer. It changes the password in five rounds with `scramble_password`, then changes it back with `descramble_password`. These two steps are inverses: one undoes the other. It compares the result with an expected five-byte value. Then it XOR-decodes a 20-byte flag with the C64 screen-code form of the accepted password. XOR is a simple bit operation that can hide and restore data. The flag format is `DrWeb2024{...}`.

All analysis was static. That means we did not run the C64 program on an emulator. We rebuilt the algorithm from the 6502 assembly source and symbol table inside the file. Assembly is the CPU's low-level instruction language. A symbol table maps names to addresses. We then reproduced the algorithm in Python.

## Technical Background

- **Commodore 64 PRG format.** A `.prg` file starts with a load address. It is two bytes, in little-endian order (low byte first). Here it is `$0801` (`01 08`). In C64 memory, the parts are: a short BASIC startup stub (a small starter program); a gap full of zeros; music data; resources; a custom character set; the main 6502 program at `$4000`; a gzip-compressed copy of the assembly listing at `$5000`; and a symbol table at `$604E`.
- **BASIC stub and entry point.** The BASIC line `10 SYS 16384` tells the computer to run the machine-code routine at `$4000`. There, the `start` routine sets up the program and starts the loop that reads the keyboard.
- **Embedded development artifacts.** At file offset `0x4801` (`$5000`), the PRG holds a gzip member (one compressed block). It expands to `sources.txt` (15,429 bytes), the full assembly source. The symbol table `crackme.sym` (2,045 bytes) gives names to routines and variables. Examples are `scramble_password=$414b`, `descramble_password=$41b8`, `check_password=$446b`, `decode_flag=$4479`, `password_data=$2310`, `password_data_need=$2315`, and `encoded_flag=$22cd`.
- **Password encoding.** The input is ten hexadecimal characters. Hex uses base 16. They are converted to five bytes. `scramble_password` runs five rounds. Each round inverts and XORs a range of bits, then swaps bytes. The high nibble (the top four bits) picks the starting bit. The low nibble plus one picks the length. `descramble_password` does the inverse.
- **Comparison bug.** `check_password` compares bytes `[4]`, `[3]`, `[2]`, and `[1]` with the expected data. It never checks byte `[0]`. So a different first byte can still pass. The program then produces the wrong XOR output.
- **Flag decoding.** `decode_flag` XORs the 20 encrypted bytes with the ten bytes of `password_string`. It repeats the key in a cycle. C64 letters are stored as screen codes `$01`–`$06`, the numbers the C64 uses to show characters. Digits stay `$30`–`$39`. So the XOR key must be converted before we can recover ASCII text.

## Analysis Overview

1. **Decrypt the WinZip AES archive.** `Unbeatable.zip` uses ZIP method 99 (WinZip AES), AE-2, AES-256 (strength 3), with DEFLATE inside. AES is an encryption method. The password `drweb` turns a 9,908-byte encrypted stream into the 24,652-byte `unbeatable.prg`. The details are in [attachments/analysis/zip_metadata.md](attachments/analysis/zip_metadata.md). The code is in [attachments/scripts/decrypt_winzip_aes.py](attachments/scripts/decrypt_winzip_aes.py).

2. **Map the PRG.** The load address is `$0801`. The gzip member at `$5000` expands to `sources.txt`. We extract the symbol table next to it as `crackme.sym`. The full memory map is in [attachments/analysis/memory_map.md](attachments/analysis/memory_map.md). The code that does this is [attachments/scripts/extract_prg_artifacts.py](attachments/scripts/extract_prg_artifacts.py).

   | Memory range | Size | Content |
   | --- | ---: | --- |
   | `$0801-$0FFF` | 2,047 bytes | BASIC startup `10 SYS 16384` and zero-filled gap |
   | `$1000-$2290` | 4,753 bytes | Music data |
   | `$2291-$2FFF` | 3,439 bytes | Resources and constants |
   | `$3000-$3FFF` | 4,096 bytes | Custom C64 character set |
   | `$4000-$4FFF` | 4,096 bytes | Main 6502 program |
   | `$5000-$604D` | 4,174 bytes | Embedded `sources.txt.gz` |
   | `$604E-$684B` | 2,045 bytes | `crackme.sym` symbol table |

3. **Read the password check.** `string_to_password` (`$40F0`) turns ten typed hex characters into five bytes. `scramble_password` (`$414B`) works on the bytes from index 4 down to 0. It uses `invert_bytestring_fast`. The five-round trace is in [attachments/analysis/round_trace.md](attachments/analysis/round_trace.md), and notes on the assembly are in [attachments/analysis/relevant_assembly.md](attachments/analysis/relevant_assembly.md).

   The expected data at `$2315` is `65 02 15 60 A7`. We apply `descramble_password` (`$41B8`) to the accepted input `783BD680A7`. This gives:

   ```text
   typed password:       78 3B D6 80 A7
   after descramble:     65 02 15 60 A7
   expected data:        65 02 15 60 A7
   ```

   The comparison routine `check_password` (`$446B`) checks bytes 4, 3, 2, and 1. It skips byte 0. For example, the source package showed that `1D45D780A7` also passes the buggy check. But it descrambles to `00 02 15 60 A7`, so the XOR output is wrong. The real solution uses the full expected vector `783BD680A7`.

4. **Recover the XOR key.** The accepted password string `783BD680A7` is stored in C64 screen codes. Letters A–F use `$01`–`$06`. Digits keep `$30`–`$39`. So the ten-byte key is:

   ```text
   37 38 33 02 04 36 38 30 01 37
   ```

5. **Decode the flag.** `decode_flag` (`$4479`) XORs the 20-byte `encoded_flag` at `$22CD`

   ```text
   73 2A 64 07 06 04 08 02 35 0B 3C 0B 00 12 35 38 0E 25 11 09
   ```

   It repeats the ten key bytes in a cycle. This produces the C64 screen-code bytes:

   ```text
   44 12 57 05 02 32 30 32 34 3C 0B 33 33 10 31 0E 36 15 10 3E
   ```

   The challenge's C64 character mapping turns these bytes into:

   ```text
   DrWeb2024{k33p1n6up}
   ```

   The byte table is in [attachments/analysis/flag_decode.md](attachments/analysis/flag_decode.md). The separate solver is [attachments/scripts/solve.py](attachments/scripts/solve.py).

6. **Verify.** Run `solve.py 783BD680A7`. It reproduces the parsed bytes, the descrambled match, the C64 screen-code key, the 20 decoded bytes, and the flag. Run it with `1D45D780A7` to see the skip-byte-0 bug and the wrong plaintext.

## Key Findings

- **Flag:** `DrWeb2024{k33p1n6up}`
- **Accepted program input:** `783BD680A7`
- **Expected five-byte data (`$2315`):** `65 02 15 60 A7`
- **Encoded flag (`$22CD`, 20 bytes):** `73 2A 64 07 06 04 08 02 35 0B 3C 0B 00 12 35 38 0E 25 11 09`
- **C64 screen-code XOR key:** `37 38 33 02 04 36 38 30 01 37`
- **Archive protection:** WinZip AES-256 (AE-2), method 99 with underlying DEFLATE; encrypted size 9,908 bytes, plaintext PRG 24,652 bytes
- **Embedded source:** `sources.txt` (15,429 bytes) at `$5000`; symbol table `crackme.sym` at `$604E`
- **Bug:** `check_password` skips byte 0. For example, `1D45D780A7` passes the check, but it decodes to the wrong string. It is not the solution.

## Lessons Learned

- We can fully reverse old computer systems with modern tools. A PRG may contain a symbol table and source that explain itself. Then 6502 code that looks opaque, or hard to understand, becomes readable.
- A comparison bug is not the intended solution. A candidate may pass one local check and still decode garbage. The correct flag must pass the whole pipeline and match the announced format.
- Character encoding matters. C64 screen codes are not PETSCII or ASCII. We must convert the key bytes correctly before XOR.
- Putting compressed assembly source and symbols inside a released binary leaks a lot of information. This is true even when the outer archive is encrypted.
- We reimplemented each transform in Python and checked intermediate values. This lets us repeat the result without running the original program.

## Defensive Insights

- Do not put source code, debug symbols, or build artifacts that reveal the plaintext in distributed binaries. Remove symbols and build-time metadata before release.
- Password or licence checks must compare every byte of the derived value. Use constant-time comparison when secrets are involved. Constant-time means the check takes the same time for any input, so timing gives an attacker no clue. A skipped byte makes bypasses and collisions easy. A collision is a different input that passes the same check.
- XOR with a key from the typed password does not keep data secret when the checker runs on your machine. We can recover the encoded flag without running the program.
- For analysts, C64 PRGs and other old binaries are safe to study with static extraction and reimplementation. Symbol tables, gzip streams inside the file, and memory maps are valuable early targets.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [attachments/run_all.sh](attachments/run_all.sh) | End-to-end reproduction wrapper |
| [attachments/scripts/decrypt_winzip_aes.py](attachments/scripts/decrypt_winzip_aes.py) | WinZip AES-256 extractor for `Unbeatable.zip` |
| [attachments/scripts/extract_prg_artifacts.py](attachments/scripts/extract_prg_artifacts.py) | Extracts embedded source, symbol table, and PRG regions |
| [attachments/scripts/solve.py](attachments/scripts/solve.py) | Reimplements descramble, check, and flag decode |
| [attachments/analysis/flag_decode.md](attachments/analysis/flag_decode.md) | Byte-by-byte XOR and screen-code table |
| [attachments/analysis/memory_map.md](attachments/analysis/memory_map.md) | C64 memory map and symbol addresses |
| [attachments/analysis/relevant_assembly.md](attachments/analysis/relevant_assembly.md) | Annotated 6502 assembly excerpts |
| [attachments/analysis/round_trace.md](attachments/analysis/round_trace.md) | Five-round scramble trace with intermediate bytes |
| [attachments/analysis/zip_metadata.md](attachments/analysis/zip_metadata.md) | ZIP/WinZip AES metadata |
| [attachments/extracted/sources.txt](attachments/extracted/sources.txt) | Recovered 6502 assembly source embedded in the PRG |
| [attachments/extracted/crackme.sym](attachments/extracted/crackme.sym) | Recovered C64 symbol table |
| [attachments/requirements.txt](attachments/requirements.txt) | Python requirements (`cryptography`) |
| [attachments/SHA256SUMS.txt](attachments/SHA256SUMS.txt) | SHA-256 hashes from the source package |
| [source/](source/) | Original package, full extracted source tree, and recursively unpacked nested archives; file inventory in [source-manifest.tsv](../source-manifest.tsv) |
| [assets/.gitkeep](assets/.gitkeep) | Placeholder; the challenge supplied no standalone image assets |

The original `Unbeatable.zip` is in [source/](source/) (password `drweb`), along with the full extracted package and the unpacked archive contents. The package includes `unbeatable.prg`, binary memory-region dumps, music data, the character set, and `sources.txt.gz`. The text analyses, the recovered assembly source and symbol table, and the scripts are also included.

## References

- [C64-Wiki — Commodore 64 memory map](https://www.c64-wiki.com/wiki/Memory_Map)
- [C64-Wiki — Program file (PRG)](https://www.c64-wiki.com/wiki/Program_file)
- [C64-Wiki — PETSCII / screen codes](https://www.c64-wiki.com/wiki/PETSCII)
- [PKWARE — APPNOTE.TXT (WinZip AES)](https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT)
- [MOS 6502 instruction reference](https://www.masswerk.at/6502/6502_instruction_set.html)

## Original Source

- **Original package:** `Unbeatable_CTF_Writeup/Unbeatable_CTF_Writeup/` (source archive `Unbeatable_CTF_Writeup.zip`).
- **Original language:** Persian.
- **Materials used:** `README.md`, `scripts/` (3 scripts), `analysis/` (5 documents), `extracted/sources.txt`, `extracted/crackme.sym`, `requirements.txt`, and `SHA256SUMS.txt`.
- **Editorial note:** This is a standardized English rewrite. We checked the byte tables and assembly excerpts against the saved analysis and solver. The originals are unchanged in the source package. Binaries, archives, and non-text binary dumps are in `source/` for archival study.
