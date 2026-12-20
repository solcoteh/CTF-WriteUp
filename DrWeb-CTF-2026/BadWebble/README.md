# BadWebble

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering — ARM firmware and file-format analysis (analytical) |
| Difficulty | Not Specified |

> **Provenance note.** The source package dates the challenge to the Dr.Web CTF 2026 (1405) event window. The flag uses the reused `DrWeb2024{...}` wrapper and does not indicate the event year. Category and difficulty are analytical. See the [repository README](../../README.md).

## Challenge Description

The challenge prompt asks, in effect, whether the user's new device can play the new video:

> "Can my new device play the new video?"

The handout is `BadWebble.tar.gz`. Despite the `.tar.gz` extension, the outer layer is OpenPGP symmetrically encrypted with the password `drweb`. After decryption, the tar archive contains three files:

| File | Size | Notes |
| --- | ---: | --- |
| `BadWebble.elf` | 10,180 bytes | ARM32 little-endian executable |
| `BadWebble.enc` | 8,192,000 bytes | Data file processed by the executable |
| `BadWebble.mp3` | 4,958,366 bytes | Decoy media file |

The goal is to recover the flag hidden in `BadWebble.enc`, whose format is `DrWeb2024{...}`. The executable was analysed statically and decoded by a Python reimplementation; it was not run on the host.

## Technical Background

`BadWebble.elf` is an ARMv4T static executable with entry point `0x9484`. Strings and library references identify it as a Siemens mobile-phone application built against **SWILIB**; its embedded path is `4:\BadWebble\BadWebble.enc`, and it also references `BadWebble.mp3` and the SWILIB call `playfile report`.

The program reads the `.enc` file in blocks of **40,960 bytes**. Since `8,192,000 / 40,960 = 200`, the file consists of exactly 200 such blocks. Inside each block, the program treats the payload as a stream of bytes and applies a periodic, position-dependent transformation.

The transformation uses a 16-entry key/operation table built near `0x840C`:

```text
index:  0     1     2     3     4     5     6     7     8     9    10    11    12    13    14    15
key:   E3    E4    DE    AD    BE    EF    DE    AD    BE    EF    DE    AD    BE    EF    A1    A2
op:    XOR   XOR   XOR   XOR   XOR   XOR   ADD   ADD   ADD   ADD   SUB   SUB   SUB   SUB   XOR   XOR
```

For each output byte position `i`, the code selects the table slot `i % 16` (via `and r2, r3, #15` at `0x852C`), applies the slot operation with its key byte modulo 256, and then rotates the result right by 3 bits (`ROR8 3`, implemented with `lsr` at `0x85B8` and `orr` at `0x85BC`). The rotation count is not stored directly: the program derives the value 3 from the initial value 255 through a chain of subtractions and XORs in `.data`.

The decoded structure is a container that includes **literal records**. A command word with high byte `0x01` denotes a packed literal frame; its low bits give the word count, and the literal words are copied into the output stream. The flag is stored as ASCII inside one such literal record.

## Analysis Overview

1. **Decrypt the OpenPGP layer.** The file signature `8C 0D 04 09` identifies an OpenPGP symmetric-encrypted packet. Decrypting with `drweb` yields a gzip-compressed tar archive containing `BadWebble.elf`, `BadWebble.enc`, and `BadWebble.mp3`. The MP3 is a decoy with Rick Astley metadata and is not required for the flag.

2. **Identify the target platform.** `file`-style inspection and selected disassembly show an ARM32 little-endian, ARMv4T, statically linked binary using Siemens SWILIB calls. Disassembly evidence is recorded in [attachments/arm-evidence.txt](attachments/arm-evidence.txt).

3. **Recover the block format.** At `0x8D54`, the program loads the block size `40,960` into the read buffer. Each 40,960-byte input block is transformed into a 40,960-byte decoded block. The decoded blocks are parsed as command/literal frames; frame type `0x01` contains inline literal words.

4. **Reconstruct the byte transform.** The 16-entry table at `0x840C` supplies the key bytes and operations. For byte index `i`:

   - `slot = i % 16`
   - if `slot` is in `0..5` or `14..15`: `b = (b XOR key[slot]) & 0xFF`
   - if `slot` is in `6..9`: `b = (b + key[slot]) & 0xFF`
   - if `slot` is in `10..13`: `b = (b - key[slot]) & 0xFF`
   - then `b = ROR8(b, 3)`

   As a sanity check, the first input byte `0xA5` XOR `0xE3` gives `0x46`; rotating right by 3 gives `0xC8`. The first four decoded bytes are `C8 0D 00 00`, i.e. the little-endian DWORD `0x0DC8` (3528).

5. **Locate the flag in the decoded stream.** Applying the transform to all 200 blocks and scanning for printable flag-shaped output locates the flag at decoded offset `0x7C472C` (8,144,684), which is inside block 199 (zero-based index 198), frame 8. The enclosing literal record starts at `0x7C4728` and contains 10 words; its command word at `0x0100000A` marks a 10-word literal of type `0x01`. The flag occupies 31 bytes of the 40-byte literal record.

6. **Verify the re-encoding.** Feeding the 31 recovered flag bytes back through the inverse transform reproduces the original `BadWebble.enc` bytes exactly, confirming that the flag is the literal data consumed by the program rather than a false positive in the decoded media stream. The solver output is preserved in [attachments/verified-output.txt](attachments/verified-output.txt).

## Key Findings

- **Flag:** `DrWeb2024{Why_Pr0_m4x_wh3n_CX?}`
- **Decoded offset:** `0x7C472C` (8,144,684) in `BadWebble.enc`
- **Container location:** block 199 (zero-based index 198), frame 8, literal record at `0x7C4728`, 10 words (`0x0100000A`)
- **Block size:** 40,960 bytes; 200 blocks total
- **Transform:** 16-byte repeating key/operation schedule plus `ROR8 3`
- **Decoy:** `BadWebble.mp3` (4,958,366 bytes) is a separate media file and not needed to recover the flag
- **Target binary:** `BadWebble.elf`, 10,180 bytes, ARMv4T static, entry `0x9484`, SHA-256 `0fac592685d14079caad255b740f2ed7cb311fed80d769be289d001db725ba47`

## Lessons Learned

- File extensions can be misleading: a `.tar.gz` handout was actually an OpenPGP-encrypted blob. Magic-byte inspection must precede extraction.
- Mobile firmware and legacy ARM binaries are still fully amenable to static analysis. Identifying the platform's calling conventions and standard library (SWILIB) makes the disassembly easier to navigate.
- Simple repeating transformations can be recovered reliably by combining constant tables with a single known example and a round-trip check.
- A full re-encoding check is the strongest evidence that a candidate literal is genuine and not an accidental printable string in a larger decoded stream.
- Decoy files in the same archive should be expected; their presence does not mean they participate in the intended path.

## Defensive Insights

- Lightweight XOR/add/sub and bit-rotation schemes provide no real confidentiality once the code and sample are available to an analyst. They should not be used to protect secrets, credentials, or licence data.
- Firmware and media applications should authenticate and integrity-check downloaded or side-loaded data. A simple obfuscation layer offers no protection against tampering or content extraction.
- Legacy embedded code frequently relies on fixed block sizes and unchecked record lengths. Reviewing command-word parsing for out-of-bounds reads is a valuable hardening step.
- For defenders investigating unknown ARM firmware, static extraction plus emulating only the data transformation is safer than executing the sample on a handset or emulator with network access.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [attachments/solve.py](attachments/solve.py) | Python reimplementation of the 16-slot transform and literal-frame extractor |
| [attachments/arm-evidence.txt](attachments/arm-evidence.txt) | Selected ARM disassembly covering table construction, operations, rotation, and block size |
| [attachments/verified-output.txt](attachments/verified-output.txt) | Recorded solver output and re-encoding verification |
| [attachments/SHA256SUMS.txt](attachments/SHA256SUMS.txt) | Hashes of the original challenge files |
| [source/](source/) | Original package, full extracted source tree, and recursively unpacked nested archives; file inventory in [source-manifest.tsv](../source-manifest.tsv) |
| [assets/.gitkeep](assets/.gitkeep) | Placeholder; no image assets were supplied |

The original PGP-encrypted `BadWebble.tar.gz`, the full extracted package, and the decrypted and unpacked `BadWebble.elf`, `BadWebble.enc`, and `BadWebble.mp3` are published under [source/](source/) (password `drweb`). The Python solver can be pointed at `source/unpacked/BadWebble_tar_gz/BadWebble.enc`.

## References

- [Siemens Mobile Hacks — SDK repository](https://github.com/siemens-mobile-hacks/sdk)
- [Siemens Mobile Hacks — SWILIB documentation](https://github.com/siemens-mobile-hacks/sdk/blob/master/swilib/README.md)
- [Cybersecurity Elite — THEM?! CTF 2026 write-up collection](https://cybersecurityelite.com/ctf-writeups/themectf-2026-writeup/) (referenced by the source write-up as related background)
- [ARM architecture reference manuals](https://developer.arm.com/documentation) — background on ARMv4T instruction encoding

## Original Source

- **Original package:** `BadWebble_Writeup_FA/` (source archive `BadWebble_Writeup_FA.zip`; includes `BadWebble_Writeup_FA/writeup-fa.html` and supporting files).
- **Original language:** Persian.
- **Materials used:** `writeup-fa.html`, `solve.py`, `arm-evidence.txt`, `verified-output.txt`, and `SHA256SUMS.txt`.
- **Editorial note:** This is an English rewrite and standardization of the source report. Technical values were cross-checked against the preserved solver evidence. Original files are unchanged in the source archive and are published under `source/`, including the encrypted challenge archive and its unpacked binaries.
