# Pytuition

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering — Python/Nuitka static analysis (analytical) |
| Difficulty | Not Specified |

> **Provenance note.** The source package dates the challenge to the Dr.Web CTF 2026 (1405) event window. The `DrWeb2024{...}` wrapper is the challenge flag format and is not evidence of the event year. Category and difficulty are analytical. See the [repository README](../../README.md).

## Challenge Description

The source write-up records the challenge hint in Persian:

> «سلام، این «بایت‌کد» شما الان توی همین اتاقه؟»

In English:

> "Hello, is this your 'bytecode' in this room right now?"

The handout is `Pytuition.7z`, protected with the password `drweb`. It contains two native executables built with **Nuitka** from Python code:

| File | Size | Format |
| --- | ---: | --- |
| `part1.bin` | 6,539,148 bytes | Linux ELF, 64-bit |
| `part2.bin` | 6,127,616 bytes | Windows PE32+, 64-bit |

The task is to recover the flag from the compiled Python constants. Both binaries were analysed **statically only**; neither was executed. The flag format is `DrWeb2024{...}`.

## Technical Background

- **Nuitka compilation.** Nuitka compiles Python modules to C and then to native executables. The resulting binary is not a normal `.pyc` file, but it still contains Python code objects, module constants, and embedded strings from the original program.
- **Split flag across two binaries.** Each executable carries one 19-character constant from its `__main__` module. The two constants are individually obfuscated with a single-byte XOR key.
- **XOR involution.** XOR with a fixed key is its own inverse: applying `x ^ 0x06` again restores the original bytes.
- **Static string extraction.** The relevant constants are visible in the binaries' embedded Python data; no disassembly of the compiled C logic is required beyond locating the constants.

## Analysis Overview

1. **Extract the archive.** Decrypt `Pytuition.7z` with password `drweb` and extract `part1.bin` and `part2.bin`. The original archive, its extracted package, and the unpacked binaries are published under [source/](source/) (password `drweb`). The scripts [attachments/inspect.sh](attachments/inspect.sh) and [attachments/reproduce.sh](attachments/reproduce.sh) document the extraction and inspection workflow (`reproduce.sh` requires a 7-Zip-compatible `7z` binary).

2. **Identify the runtime.** File-format and structure inspection shows that both binaries are Nuitka-compiled standalone executables rather than ordinary Python bytecode files. The hint about "bytecode" points to the embedded Python module data.

3. **Extract the two constants.** Searching the `__main__` constant data yields:

   | Binary | Embedded constant |
   | --- | --- |
   | `part1.bin` | `BtQcd4642}j5R3Y0c1Y` |
   | `part2.bin` | `36k5Yv_1n6hYb5l2PS{` |

   Each constant is 19 ASCII characters. The extracted strings are preserved in [attachments/evidence/constant_strings.txt](attachments/evidence/constant_strings.txt).

4. **Decode with XOR `0x06`.** XORing every character of each constant with `0x06` gives:

   | Binary | Decoded text |
   | --- | --- |
   | `part1.bin` | `DrWeb2024{l3T5_6e7_` |
   | `part2.bin` | `50m3_pY7h0n_d3j4VU}` |

5. **Concatenate in order.** The flag is split across the two parts in filename order:

   ```text
   DrWeb2024{l3T5_6e7_50m3_pY7h0n_d3j4VU}
   ```

   The no-dependency solver [attachments/solve.py](attachments/solve.py) implements the extraction and XOR. Its `--verify` mode can re-read the binary files and confirm the two 19-character constants. The output was independently checked and reports a 38-character flag and internal consistency `OK`.

## Key Findings

- **Flag:** `DrWeb2024{l3T5_6e7_50m3_pY7h0n_d3j4VU}`
- **Leetspeak reading:** "Let's get some Python deja vu"
- **Part 1 constant:** `BtQcd4642}j5R3Y0c1Y` → `DrWeb2024{l3T5_6e7_`
- **Part 2 constant:** `36k5Yv_1n6hYb5l2PS{` → `50m3_pY7h0n_d3j4VU}`
- **Obfuscation:** single-byte XOR with key `0x06`
- **Flag length:** 38 characters
- **Tooling:** solver uses only the Python standard library; both extracted binaries are published under `source/unpacked/Pytuition_7z/`

## Lessons Learned

- "Bytecode" hints should not be taken literally. Nuitka binaries are native executables, but their embedded Python constants and module data remain recoverable.
- Splitting a flag across two files and applying a trivial per-byte transform is a common low-cost obfuscation pattern; each constant can be validated independently before concatenation.
- XOR is an involution, which makes verification cheap: re-encoding the decoded text must reproduce the extracted constants exactly.
- Static extraction avoids the need to run unknown Linux and Windows executables, which is both safer and faster.
- The source package documents that the two binary parts were not attached separately; the original 7z archive and both unpacked parts are now published under `source/`.

## Defensive Insights

- Nuitka packaging is not an obfuscation boundary for secrets. Any constant shipped in a client-side executable can be extracted by an analyst.
- Sensitive keys or validation material should never be embedded in desktop applications; use server-side checks or hardware-backed key storage where appropriate.
- Single-byte XOR is trivially reversible and should not be treated as protection for strings or configuration.
- Defenders should note that portable Python-to-native packaging is used by both legitimate software and malware. Static extraction of module constants is a useful, safe first triage step before deciding whether dynamic analysis is warranted.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [assets/ascii_art.png](assets/ascii_art.png) | ASCII-art evidence image from the source package (not required for the flag) |
| [attachments/solve.py](attachments/solve.py) | Standard-library solver for the XOR decode and flag assembly |
| [attachments/inspect.sh](attachments/inspect.sh) | Static inspection helper |
| [attachments/reproduce.sh](attachments/reproduce.sh) | Reproduction helper; requires an external `7z` binary |
| [attachments/evidence/constant_strings.txt](attachments/evidence/constant_strings.txt) | Extracted 19-character constants |
| [attachments/SHA256SUMS.txt](attachments/SHA256SUMS.txt) | Hashes from the source package |
| [attachments/requirements.txt](attachments/requirements.txt) | Python requirements |
| [source/](source/) | Original package, full extracted source tree, and recursively unpacked nested archives; file inventory in [source-manifest.tsv](../source-manifest.tsv) |

The original `Pytuition.7z`, the complete extracted package, and both unpacked binaries `part1.bin` and `part2.bin` are published under [source/](source/) (password `drweb`). The solver can be re-run with `python solve.py --verify source/unpacked/Pytuition_7z/part1.bin source/unpacked/Pytuition_7z/part2.bin`. On Windows, Defender may quarantine `part2.bin` on checkout; the original encrypted 7z remains the canonical copy.

## References

- [Nuitka — User Manual](https://nuitka.net/doc/user-manual.html)
- [Python documentation — `dis` (disassembler for Python bytecode)](https://docs.python.org/3/library/dis.html)

## Original Source

- **Original package:** `Pytuition_CTF_Writeup/Pytuition_CTF_Writeup/` (source archive `Pytuition_CTF_Writeup.zip`).
- **Original language:** Persian.
- **Materials used:** `README.md`, `solve.py`, `inspect.sh`, `reproduce.sh`, `evidence/constant_strings.txt`, `evidence/ascii_art.png`, `SHA256SUMS.txt`, and `requirements.txt`.
- **Editorial note:** This is a standardized English rewrite. The source package did not attach the two extracted binaries separately; the original `Pytuition.7z`, the full extracted package, and both unpacked binaries are published under `source/`.
