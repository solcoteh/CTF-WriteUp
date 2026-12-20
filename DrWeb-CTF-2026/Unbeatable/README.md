# Unbeatable

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering — Commodore 64 / 6502 assembly (analytical) |
| Difficulty | Not Specified |

> **Provenance note.** The source package dates the challenge to the Dr.Web CTF 2026 (1405) event window. The `DrWeb2024{...}` wrapper is the challenge flag format and is not evidence of the event year. Category and difficulty are analytical. See the [repository README](../../README.md).

## Challenge Description

The challenge archive is `Unbeatable.zip`, protected with the password `drweb`. The source package does not preserve a separate prose prompt; the challenge material is a single Commodore 64 program file, `unbeatable.prg` (24,652 bytes).

The program is a C64 password crackme. It implements a reversible five-round `scramble_password` / `descramble_password` transformation, compares the descrambled input against an expected five-byte value, and then XOR-decodes a 20-byte flag with the C64 screen-code form of the accepted password. The flag format is `DrWeb2024{...}`.

All analysis was static. The C64 program was not run on a host emulator; the algorithm was reconstructed from the embedded 6502 assembly source and symbol table and reproduced in Python.

## Technical Background

- **Commodore 64 PRG format.** A `.prg` file starts with a two-byte little-endian load address, here `$0801` (`01 08`). The program is laid out in C64 memory as a BASIC startup stub, a zero-filled gap, music data, resources, a custom character set, the main 6502 program at `$4000`, an embedded gzip-compressed assembly listing at `$5000`, and a symbol table at `$604E`.
- **BASIC stub and entry point.** The BASIC line `10 SYS 16384` transfers control to `$4000`, where the `start` routine initializes the program and enters the keyboard loop.
- **Embedded development artifacts.** At file offset `0x4801` (`$5000`), the PRG contains a gzip member that expands to `sources.txt` (15,429 bytes), the full assembly source. The symbol table `crackme.sym` (2,045 bytes) maps routine and variable names such as `scramble_password=$414b`, `descramble_password=$41b8`, `check_password=$446b`, `decode_flag=$4479`, `password_data=$2310`, `password_data_need=$2315`, and `encoded_flag=$22cd`.
- **Password encoding.** Input is ten hexadecimal characters converted to five bytes. `scramble_password` runs five rounds of bit-range inversion/XOR and byte swapping; the high nibble selects the starting bit, and the low nibble plus one selects the length. `descramble_password` is the inverse.
- **Comparison bug.** `check_password` compares bytes `[4]`, `[3]`, `[2]`, and `[1]` with the expected data, but skips byte `[0]`. As a result a different first byte can still pass the comparison and produce a wrong XOR output.
- **Flag decoding.** `decode_flag` XORs the 20 encrypted bytes with the ten bytes of `password_string` used cyclically. C64 letters are stored as screen codes `$01`–`$06` while digits retain `$30`–`$39`, so the XOR key must be converted before ASCII recovery.

## Analysis Overview

1. **Decrypt the WinZip AES archive.** `Unbeatable.zip` uses ZIP method 99 (WinZip AES), AE-2, AES-256 (strength 3), and DEFLATE as the underlying compression. The password `drweb` decrypts a 9,908-byte encrypted stream into the 24,652-byte `unbeatable.prg`. Details are recorded in [attachments/analysis/zip_metadata.md](attachments/analysis/zip_metadata.md); the implementation is [attachments/scripts/decrypt_winzip_aes.py](attachments/scripts/decrypt_winzip_aes.py).

2. **Map the PRG.** The load address is `$0801`. The embedded gzip member at `$5000` expands to `sources.txt`, and the adjacent symbol table is extracted as `crackme.sym`. The full memory map is documented in [attachments/analysis/memory_map.md](attachments/analysis/memory_map.md) and implemented by [attachments/scripts/extract_prg_artifacts.py](attachments/scripts/extract_prg_artifacts.py).

   | Memory range | Size | Content |
   | --- | ---: | --- |
   | `$0801-$0FFF` | 2,047 bytes | BASIC startup `10 SYS 16384` and zero-filled gap |
   | `$1000-$2290` | 4,753 bytes | Music data |
   | `$2291-$2FFF` | 3,439 bytes | Resources and constants |
   | `$3000-$3FFF` | 4,096 bytes | Custom C64 character set |
   | `$4000-$4FFF` | 4,096 bytes | Main 6502 program |
   | `$5000-$604D` | 4,174 bytes | Embedded `sources.txt.gz` |
   | `$604E-$684B` | 2,045 bytes | `crackme.sym` symbol table |

3. **Read the password check.** `string_to_password` (`$40F0`) converts ten typed hex characters into five bytes. `scramble_password` (`$414B`) processes the bytes from index 4 down to 0 using `invert_bytestring_fast`; the 5-round trace is in [attachments/analysis/round_trace.md](attachments/analysis/round_trace.md), and annotated excerpts are in [attachments/analysis/relevant_assembly.md](attachments/analysis/relevant_assembly.md).

   The expected data at `$2315` is `65 02 15 60 A7`. Applying `descramble_password` (`$41B8`) to the accepted input `783BD680A7` gives:

   ```text
   typed password:       78 3B D6 80 A7
   after descramble:     65 02 15 60 A7
   expected data:        65 02 15 60 A7
   ```

   The comparison routine `check_password` (`$446B`) checks bytes 4, 3, 2, and 1 and skips byte 0. For example, the source package verified that `1D45D780A7` also passes the buggy check but descrambles to `00 02 15 60 A7`, producing the wrong XOR output. The genuine solution uses the full expected vector `783BD680A7`.

4. **Recover the XOR key.** The accepted password string `783BD680A7` is stored in C64 screen codes, where letters A–F occupy `$01`–`$06` and digits keep `$30`–`$39`. The ten-byte key is therefore:

   ```text
   37 38 33 02 04 36 38 30 01 37
   ```

5. **Decode the flag.** `decode_flag` (`$4479`) XORs the 20-byte `encoded_flag` at `$22CD`

   ```text
   73 2A 64 07 06 04 08 02 35 0B 3C 0B 00 12 35 38 0E 25 11 09
   ```

   cyclically with the ten key bytes, producing the C64 screen-code bytes:

   ```text
   44 12 57 05 02 32 30 32 34 3C 0B 33 33 10 31 0E 36 15 10 3E
   ```

   Mapped through the challenge's C64 character mapping, these bytes spell:

   ```text
   DrWeb2024{k33p1n6up}
   ```

   The byte table is reproduced in [attachments/analysis/flag_decode.md](attachments/analysis/flag_decode.md), and the standalone solver is [attachments/scripts/solve.py](attachments/scripts/solve.py).

6. **Verify.** Running `solve.py 783BD680A7` reproduces the parsed bytes, the descrambled match, the C64 screen-code key, the 20 decoded bytes, and the flag. Running it with `1D45D780A7` demonstrates the skip-byte-0 bug and the wrong plaintext.

## Key Findings

- **Flag:** `DrWeb2024{k33p1n6up}`
- **Accepted program input:** `783BD680A7`
- **Expected five-byte data (`$2315`):** `65 02 15 60 A7`
- **Encoded flag (`$22CD`, 20 bytes):** `73 2A 64 07 06 04 08 02 35 0B 3C 0B 00 12 35 38 0E 25 11 09`
- **C64 screen-code XOR key:** `37 38 33 02 04 36 38 30 01 37`
- **Archive protection:** WinZip AES-256 (AE-2), method 99 with underlying DEFLATE; encrypted size 9,908 bytes, plaintext PRG 24,652 bytes
- **Embedded source:** `sources.txt` (15,429 bytes) at `$5000`; symbol table `crackme.sym` at `$604E`
- **Bug:** `check_password` does not compare byte 0, so e.g. `1D45D780A7` passes the check but yields a wrong decoded string; it is not the solution

## Lessons Learned

- Retro platforms are fully reversible with modern tooling. Embedded symbol tables and self-documenting source inside a PRG turn what looks like opaque 6502 code into readable routines.
- A comparison bug does not define the intended solution. A candidate that passes a local check may still decode garbage; the correct flag must satisfy the complete pipeline and announced format.
- Character encoding matters. C64 screen codes are not PETSCII or ASCII; converting the key bytes correctly is essential before XOR.
- Storing compressed assembly source and symbols inside a release binary is a major information leak, even when the outer archive is encrypted.
- Reimplementing each transform in Python with intermediate-value assertions makes the result reproducible without running the original program.

## Defensive Insights

- Do not embed source code, debug symbols, or plaintext-equivalent build artifacts in distributed binaries. Strip symbols and remove build-time metadata before release.
- Password or licence checks must compare every byte of the derived value and use constant-time comparison where secrets are involved. A skipped byte can make bypasses and collisions trivial.
- XOR with a key derived from the typed password provides no confidentiality once the checker is local; encoded flag data can be recovered statically.
- For analysts, Commodore 64 PRGs and other retro binaries can be handled safely with static extraction and reimplementation. Symbol tables, embedded gzip streams, and memory maps are high-value early targets.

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

The original `Unbeatable.zip`, the complete extracted package (including `unbeatable.prg`, binary memory-region dumps, music data, character set, and `sources.txt.gz`), and the unpacked archive contents are published under [source/](source/) (password `drweb`). Text analyses, the recovered assembly source and symbol table, and the scripts are also included.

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
- **Editorial note:** This is a standardized English rewrite. The byte tables and assembly excerpts were cross-checked against the preserved analysis and solver. Originals remain unchanged in the source package; binaries, archives, and non-text binary dumps are published under `source/` for archival study.
