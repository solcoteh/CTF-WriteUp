# Pytuition

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering — Python/Nuitka static analysis (analytical) |
| Difficulty | Not Specified |

> **Provenance note.** The source package puts this challenge in the Dr.Web CTF 2026 (1405) event window. The `DrWeb2024{...}` wrapper is only the flag format. It is not proof of the event year. The category and difficulty come from analysis. See the [event README](../README.md).

## Challenge Description

The original write-up gives the hint in Persian:

> «سلام، این «بایت‌کد» شما الان توی همین اتاقه؟»

In English:

> "Hello, is this your 'bytecode' in this room right now?"

The handout is `Pytuition.7z`. It is protected with the password `drweb`. It holds two native programs (executables) built from Python code with **Nuitka**:

| File | Size | Format |
| --- | ---: | --- |
| `part1.bin` | 6,539,148 bytes | Linux ELF, 64-bit |
| `part2.bin` | 6,127,616 bytes | Windows PE32+, 64-bit |

The task is to get the flag from the compiled Python constants. We looked at both binaries but did not run them (**static analysis only**). The flag format is `DrWeb2024{...}`.

## Technical Background

- **Nuitka compilation.** Nuitka turns Python code into C code. Then it builds a native program from the C code. The result is not a normal `.pyc` file. But it still holds Python code objects, module constants, and text strings from the first program.
- **The flag is split across two binaries.** Each program carries one constant of 19 characters from its `__main__` module. A one-byte XOR key hides each constant.
- **XOR is its own inverse.** XOR is a simple operation on bits. If you XOR the same data with the same key twice, you get the first data back. So `x ^ 0x06` restores the first bytes.
- **Reading strings without running the code.** The constants we need are inside the Python data in the binaries. We only need to find them. We do not need to disassemble (read the machine code of) the compiled C logic.

## Analysis Overview

1. **Extract the archive.** Open `Pytuition.7z` with the password `drweb` and extract `part1.bin` and `part2.bin`. The original archive, the extracted package, and the unpacked binaries are in [source/](source/) (password `drweb`). The scripts [attachments/inspect.sh](attachments/inspect.sh) and [attachments/reproduce.sh](attachments/reproduce.sh) show the extraction and inspection steps. `reproduce.sh` needs a `7z` program that can read 7-Zip files.

2. **Find out what the programs are.** We looked at the file format and the structure. Both binaries are standalone Nuitka programs, not normal Python bytecode files. The hint about "bytecode" points to the Python module data inside them.

3. **Find the two constants.** We searched the `__main__` constant data and found:

   | Binary | Embedded constant |
   | --- | --- |
   | `part1.bin` | `BtQcd4642}j5R3Y0c1Y` |
   | `part2.bin` | `36k5Yv_1n6hYb5l2PS{` |

   Each constant has 19 ASCII characters. The strings we found are saved in [attachments/evidence/constant_strings.txt](attachments/evidence/constant_strings.txt).

4. **Decode with XOR `0x06`.** We XORed every character of each constant with `0x06`. Here is the result:

   | Binary | Decoded text |
   | --- | --- |
   | `part1.bin` | `DrWeb2024{l3T5_6e7_` |
   | `part2.bin` | `50m3_pY7h0n_d3j4VU}` |

5. **Join the parts in order.** The flag is split across the two parts. Put them together in filename order:

   ```text
   DrWeb2024{l3T5_6e7_50m3_pY7h0n_d3j4VU}
   ```

   The solver [attachments/solve.py](attachments/solve.py) needs no extra libraries. It does the extraction and the XOR. Its `--verify` mode reads the binary files again and checks the two 19-character constants. The output was checked a second way. It reports a 38-character flag and `OK` for internal consistency.

## Key Findings

- **Flag:** `DrWeb2024{l3T5_6e7_50m3_pY7h0n_d3j4VU}`
- **Leetspeak reading:** (letters and numbers that look like letters) "Let's get some Python deja vu"
- **Part 1 constant:** `BtQcd4642}j5R3Y0c1Y` → `DrWeb2024{l3T5_6e7_`
- **Part 2 constant:** `36k5Yv_1n6hYb5l2PS{` → `50m3_pY7h0n_d3j4VU}`
- **Obfuscation:** one-byte XOR with key `0x06`
- **Flag length:** 38 characters
- **Tooling:** the solver uses only the Python standard library; both extracted binaries are in `source/unpacked/Pytuition_7z/`

## Lessons Learned

- A "bytecode" hint does not always mean real bytecode. Nuitka programs are native executables, but we can still find the Python constants and module data inside them.
- Splitting a flag across two files and applying a simple transform to each byte is a common, cheap way to hide it. We can check each constant alone before we join them.
- XOR is its own inverse, so checking is easy. If we XOR the decoded text again, we must get exactly the constants we found.
- Reading the files without running them means we do not run unknown Linux and Windows programs. That is safer and faster.
- The source package says the two binary parts were not attached separately. The original 7z archive and both unpacked parts are now in `source/`.

## Defensive Insights

- Nuitka packaging does not hide secrets. If a constant is inside a program on the user's computer, an analyst can extract it.
- Do not put secret keys or check data inside desktop apps. Use checks on the server, or key storage backed by hardware, when it fits.
- A one-byte XOR is easy to reverse. It is not protection for strings or settings.
- Defenders should know that this kind of Python-to-native packaging is used by both good software and malware. Reading module constants statically is a useful and safe first step. Then you can decide if you need dynamic analysis (running the program).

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

The original `Pytuition.7z`, the full extracted package, and both unpacked binaries `part1.bin` and `part2.bin` are in [source/](source/) (password `drweb`). You can run the solver again with `python solve.py --verify source/unpacked/Pytuition_7z/part1.bin source/unpacked/Pytuition_7z/part2.bin`. On Windows, Defender may quarantine `part2.bin` when you check the files out. The original encrypted 7z is still the main copy.

## References

- [Nuitka — User Manual](https://nuitka.net/doc/user-manual.html)
- [Python documentation — `dis` (disassembler for Python bytecode)](https://docs.python.org/3/library/dis.html)

## Original Source

- **Original package:** `Pytuition_CTF_Writeup/Pytuition_CTF_Writeup/` (source archive `Pytuition_CTF_Writeup.zip`).
- **Original language:** Persian.
- **Materials used:** `README.md`, `solve.py`, `inspect.sh`, `reproduce.sh`, `evidence/constant_strings.txt`, `evidence/ascii_art.png`, `SHA256SUMS.txt`, and `requirements.txt`.
- **Editorial note:** This is a standard English rewrite. The source package did not attach the two extracted binaries separately. The original `Pytuition.7z`, the full extracted package, and both unpacked binaries are in `source/`.
