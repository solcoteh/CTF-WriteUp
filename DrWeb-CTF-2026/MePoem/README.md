# MePoem

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering — esoteric language / Shakespeare Programming Language (analytical) |
| Difficulty | Not Specified |

> **Where this comes from.** The source package says the challenge was from the Dr.Web CTF 2026 (1405) event. The `DrWeb2024{...}` wrapper is just the flag format. It does not show the event year. The category and difficulty come from our analysis. See the [event README](../README.md).

## Challenge Description

The source write-up gives this challenge description:

> "I wrote you a poem. Believe me, there is no hidden meaning in it."

The archive `MePoem.7z` has the password `drweb`. It does not contain poetry or steganography. Steganography means hiding data inside another file. It contains one executable text file, `script.txt`, written in the **Shakespeare Programming Language (SPL)**. SPL is a programming language that looks like a Shakespeare play. Running or interpreting the SPL program produces the flag one character at a time. The flag format is `DrWeb2024{...}`.

## Technical Background

- **7z container.** `MePoem.7z` is a small 7z archive. It uses AES-256-CBC and an SHA-256-based key derivation function with `2^19` rounds, then LZMA2 compression. A key derivation function turns a password into a key. Decrypting the stream gives the 43,639-byte SPL source.
- **Shakespeare Programming Language.** In SPL, characters are variables, often stacks. A stack is a list where we add and remove items at one end. Stage directions assign values. Sentences are statements. Poetic values are numbers: a noun has value ±1, each adjective doubles the value, and `nothing` is zero. Statements such as `Remember` and `Recall` push to and pop from character stacks. Questions perform comparisons. `Let us proceed to scene ...` performs jumps.
- **Character-by-character output.** The program uses `Speak your mind!`, which outputs the current value as an ASCII character. The sequence of 49 such outputs makes the flag.

## Analysis Overview

1. **Extract the archive.** `MePoem.7z` is 6,194 bytes with SHA-256 `8cc0a56a842fe2e1de5d25c9c50f10a713f519a858132d863a0b7c24f1ee5214`. The AES-256-CBC layer uses `2^19` SHA-256 KDF rounds. The data stream begins at offset 32, has length 6,032 bytes, and decrypts to 6,018 bytes. LZMA2 decompression with a 49,152-byte dictionary gives `script.txt` (43,639 bytes, 759 lines, CRC32 `7ddbc2ba`, SHA-256 `d1a0a3b97b969e18705e1ca026722abc5e5276dfc280e0a2d75d189b2c154f11`). The extraction script and its check are in [attachments/tools/extract.py](attachments/tools/extract.py).

2. **Read the play.** The SPL source is titled **"The Great Crusade."** and uses four characters:

   | Character | Role in the source analysis |
   | --- | --- |
   | Brutus | Main value / present-and-past stack |
   | Titus | Temporary and future stack values |
   | Cassius | Zero reference |
   | Ulysses | Conditions and stack operations |

   Act I has the main performance. Scene I sets up the characters. Scene II runs a loop. It compares Brutus with Cassius (`Are you as happy as me?`). When they are equal, it goes to Scene III. Scene III ("A rotten Heaven.") builds and outputs the flag characters. Jumps such as `Let us proceed to scene III!` and `Let us proceed to scene II!` control the loop.

3. **Reconstruct the output.** SPL arithmetic phrases build each ASCII code. `Speak your mind!` outputs it. `Speak your mind` occurs 49 times in `script.txt`. Decoding those 49 output values gives the byte sequence recorded in the source package:

   ```text
   68 114 87 101 98 50 48 50 52 123 119 51 98 95 111 114 95 110 48 55 95 55 48 95 119 51 98 95 55 104 52 116 95 49 115 95 55 104 101 95 113 117 51 115 116 49 48 110 125
   ```

   Interpreted as ASCII, this is:

   ```text
   DrWeb2024{w3b_or_n07_70_w3b_7h4t_1s_7he_qu3st10n}
   ```

   The ASCII output is also in [attachments/output_ascii.txt](attachments/output_ascii.txt).

4. **Reproduce the output with an interpreter.** [attachments/tools/run_shakespearelang.py](attachments/tools/run_shakespearelang.py) interprets `script.txt` with the pure-Python `shakespearelang` interpreter (1.0.0, see [attachments/tools/requirements-spl.txt](attachments/tools/requirements-spl.txt)). It captures stdout and checks that the output is exactly the 49-character flag. It needs no C toolchain, `spl2c`, or `libspl`. The older [attachments/tools/run_reference.sh](attachments/tools/run_reference.sh) helper is kept as provenance. Provenance is a record of where the work came from. The run is recorded in [attachments/evidence/execution.log](attachments/evidence/execution.log).

## Key Findings

- **Flag:** `DrWeb2024{w3b_or_n07_70_w3b_7h4t_1s_7he_qu3st10n}`
- **Leetspeak reading:** "web or not to web, that is the question" — a wordplay on Hamlet's soliloquy
- **Source artifact:** `script.txt`, 43,639 bytes, 759 lines, SHA-256 `d1a0a3b97b969e18705e1ca026722abc5e5276dfc280e0a2d75d189b2c154f11`
- **Output count:** 49 `Speak your mind!` character outputs
- **Archive parameters:** AES-256-CBC, `2^19` SHA-256 KDF rounds, LZMA2 49,152-byte dictionary
- **Verification:** `run_shakespearelang.py` with `shakespearelang 1.0.0` reproduces the exact 49-character output and asserts it against `flag.txt`

## Lessons Learned

- Challenge descriptions are often misleading on purpose. It said "A poem with no hidden meaning," but it was an executable SPL program.
- Esoteric languages can be solved by mapping their constructs to a small interpreter model. An esoteric language is an unusual one. SPL's stack operations and poetic number expressions are systematic once we identify the character roles.
- Counting output statements and mapping them to ASCII byte sequences is a useful cross-check. It checks our work against evaluating every statement by hand.
- Reproducibility depends on bundled tooling. A pure-Python interpreter is enough to run this SPL program. Recording the exact interpreter version makes the result repeatable.
- The `DrWeb2024` wrapper is just the flag format. The plaintext itself is a pun on a well-known literary line.

## Defensive Insights

- Text files can be executable in another language or runtime. File-type identification should look at more than extensions and obvious binary headers.
- Esoteric-language source in an incident or challenge should be analysed with a controlled interpreter. Never blindly run generated C code or commands from an untrusted script.
- For detection, unusual combinations of literary text, stack-push keywords, and character-output statements can point to SPL or similar esoteric-language payloads. But such content is rare in production.
- Reproducibility and clear dependencies matter for forensic reports. If a claim relies on a toolchain we do not have, the report should say so.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [attachments/source/script.txt](attachments/source/script.txt) | The 759-line Shakespeare Programming Language program |
| [attachments/tools/extract.py](attachments/tools/extract.py) | Reproducible 7z extraction script (requires `py7zr`) |
| [attachments/tools/run_shakespearelang.py](attachments/tools/run_shakespearelang.py) | Runs the play with `shakespearelang` and asserts the exact flag |
| [attachments/tools/requirements-spl.txt](attachments/tools/requirements-spl.txt) | Pinned interpreter dependency (`shakespearelang==1.0.0`) |
| [attachments/evidence/execution.log](attachments/evidence/execution.log) | Interpreter version, script hash and verified output |
| [attachments/tools/run_reference.sh](attachments/tools/run_reference.sh) | Legacy reference runner; requires external `spl2c` and `libspl` |
| [attachments/output_ascii.txt](attachments/output_ascii.txt) | Reconstructed ASCII output |
| [attachments/flag.txt](attachments/flag.txt) | Recovered flag |
| [attachments/requirements.txt](attachments/requirements.txt) | Python requirements for extraction |
| [attachments/SHA256SUMS.txt](attachments/SHA256SUMS.txt) | SHA-256 hashes of source artifacts |
| [source/](source/) | Original package, full extracted source tree, and recursively unpacked nested archives; file inventory in [source-manifest.tsv](../source-manifest.tsv) |
| [assets/.gitkeep](assets/.gitkeep) | Placeholder; the challenge supplied no image assets |

The original `MePoem.7z` archive, the full extracted package, and the unpacked `script.txt` (password `drweb`) are in [source/](source/). The extracted `script.txt` is also included as [attachments/source/script.txt](attachments/source/script.txt).

## References

- [Shakespeare Programming Language documentation](https://krayon.github.io/shakespearelang/docs/shakespeare.html)
- [krayon/shakespearelang on GitHub](https://github.com/krayon/shakespearelang)
- [7-Zip — 7z format and AES encryption](https://www.7-zip.org/7z.html)

## Original Source

- **Original package:** `CTF_MePoem_Full_Package/CTF_MePoem_Package/` (source archive `CTF_MePoem_Full_Package.zip`).
- **Original language:** Persian.
- **Materials used:** the source package's `README.md`, `flag.txt`, `output_ascii.txt`, `tools/extract.py`, `tools/run_reference.sh`, and `source/script.txt`.
- **Editorial note:** This is a standardized English rewrite. The SPL source and helper scripts are copied unchanged from the source package. The archive `MePoem.7z` is under `source/`. The play now runs with the pure-Python `shakespearelang` interpreter instead of the unavailable `spl2c`/`libspl` toolchain.
