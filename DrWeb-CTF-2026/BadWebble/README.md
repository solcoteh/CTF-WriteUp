# BadWebble

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering — ARM firmware and file-format analysis (analytical) |
| Difficulty | Not Specified |

> **Provenance note.** The source package says the challenge is from the Dr.Web CTF 2026 (1405) event. The flag uses the old `DrWeb2024{...}` wrapper, so it does not show the event year. The category and difficulty come from our analysis. See the [event README](../README.md).

## Challenge Description

The challenge asks, in simple words: can the user's new device play the new video?

> "Can my new device play the new video?"

The handout is `BadWebble.tar.gz`. The name ends in `.tar.gz`, but the outer layer is really an OpenPGP symmetric encryption. The password is `drweb`. After decryption, the tar archive holds three files:

| File | Size | Notes |
| --- | ---: | --- |
| `BadWebble.elf` | 10,180 bytes | ARM32 little-endian executable |
| `BadWebble.enc` | 8,192,000 bytes | Data file processed by the executable |
| `BadWebble.mp3` | 4,958,366 bytes | Decoy media file |

The goal is to find the flag hidden in `BadWebble.enc`. The flag format is `DrWeb2024{...}`. We studied the executable without running it (static analysis), and a Python reimplementation decoded the data. The executable was never run on the host.

## Technical Background

`BadWebble.elf` is a static ARMv4T executable. Its entry point is `0x9484`. Strings and library names show it is a Siemens mobile-phone application built with **SWILIB**. Its embedded path is `4:\BadWebble\BadWebble.enc`. It also mentions `BadWebble.mp3` and the SWILIB call `playfile report`.

The program reads the `.enc` file in blocks of **40,960 bytes**. Because `8,192,000 / 40,960 = 200`, the file is exactly 200 blocks. Inside each block, the program treats the data as a stream of bytes. It applies a transformation that repeats and depends on the byte position.

The transformation uses a 16-entry key/operation table built near `0x840C`:

```text
index:  0     1     2     3     4     5     6     7     8     9    10    11    12    13    14    15
key:   E3    E4    DE    AD    BE    EF    DE    AD    BE    EF    DE    AD    BE    EF    A1    A2
op:    XOR   XOR   XOR   XOR   XOR   XOR   ADD   ADD   ADD   ADD   SUB   SUB   SUB   SUB   XOR   XOR
```

For each output byte position `i`, the code picks table slot `i % 16` (with `and r2, r3, #15` at `0x852C`). It applies the slot operation with its key byte, modulo 256. Then it rotates the result right by 3 bits (`ROR8 3`, done with `lsr` at `0x85B8` and `orr` at `0x85BC`). The rotation count is not stored directly. The program starts from 255 and gets the value 3 through a chain of subtractions and XORs in `.data`.

The decoded data is a container with **literal records**. A command word with high byte `0x01` marks a packed literal frame. Its low bits give the word count, and the literal words are copied into the output stream. The flag is stored as ASCII text inside one of these literal records.

## Analysis Overview

1. **Decrypt the OpenPGP layer.** The file signature `8C 0D 04 09` shows an OpenPGP symmetric-encrypted packet. Decrypting with `drweb` gives a gzip-compressed tar archive. It contains `BadWebble.elf`, `BadWebble.enc`, and `BadWebble.mp3`. The MP3 is a decoy with Rick Astley metadata, and we do not need it for the flag.

2. **Identify the target platform.** A `file`-style check and some disassembly show an ARM32 little-endian, ARMv4T, statically linked binary. It uses Siemens SWILIB calls. The disassembly evidence is in [attachments/arm-evidence.txt](attachments/arm-evidence.txt).

3. **Find the block format.** At `0x8D54`, the program loads the block size `40,960` into the read buffer. Each 40,960-byte input block becomes a 40,960-byte decoded block. The decoded blocks are parsed as command/literal frames. Frame type `0x01` holds inline literal words.

4. **Rebuild the byte transform.** The 16-entry table at `0x840C` supplies the key bytes and operations. For byte index `i`:

   - `slot = i % 16`
   - if `slot` is in `0..5` or `14..15`: `b = (b XOR key[slot]) & 0xFF`
   - if `slot` is in `6..9`: `b = (b + key[slot]) & 0xFF`
   - if `slot` is in `10..13`: `b = (b - key[slot]) & 0xFF`
   - then `b = ROR8(b, 3)`

   As a quick check, the first input byte `0xA5` XOR `0xE3` gives `0x46`. Rotating it right by 3 gives `0xC8`. The first four decoded bytes are `C8 0D 00 00`. As a little-endian DWORD, that is `0x0DC8` (3528).

5. **Find the flag in the decoded stream.** We applied the transform to all 200 blocks and looked for printable text shaped like a flag. The flag is at decoded offset `0x7C472C` (8,144,684). That is inside block 199 (zero-based index 198), frame 8. The literal record around it starts at `0x7C4728` and holds 10 words. Its command word at `0x0100000A` marks a 10-word literal of type `0x01`. The flag takes 31 bytes of the 40-byte literal record.

6. **Check the result by re-encoding.** We fed the 31 recovered flag bytes back through the inverse transform. This reproduces the original `BadWebble.enc` bytes exactly. So the flag is real literal data used by the program, not a false positive in the decoded media stream. The solver output is saved in [attachments/verified-output.txt](attachments/verified-output.txt).

## Key Findings

- **Flag:** `DrWeb2024{Why_Pr0_m4x_wh3n_CX?}`
- **Decoded offset:** `0x7C472C` (8,144,684) in `BadWebble.enc`
- **Container location:** block 199 (zero-based index 198), frame 8, literal record at `0x7C4728`, 10 words (`0x0100000A`)
- **Block size:** 40,960 bytes; 200 blocks total
- **Transform:** 16-byte repeating key/operation schedule plus `ROR8 3`
- **Decoy:** `BadWebble.mp3` (4,958,366 bytes) is a separate media file. We do not need it to recover the flag.
- **Target binary:** `BadWebble.elf`, 10,180 bytes, ARMv4T static, entry `0x9484`, SHA-256 `0fac592685d14079caad255b740f2ed7cb311fed80d769be289d001db725ba47`

## Lessons Learned

- File extensions can mislead. A `.tar.gz` handout was really an OpenPGP-encrypted blob. Always check magic bytes before extracting.
- Mobile firmware and old ARM binaries can still be analysed statically. If you know the platform's calling conventions and standard library (SWILIB), the disassembly is easier to follow.
- You can recover simple repeating transformations reliably. Combine the constant tables, one known example, and a round-trip check.
- A full re-encoding check is the strongest proof that a candidate literal is real. It shows it is not just an accidental printable string in a larger decoded stream.
- Expect decoy files in the same archive. A decoy is not part of the intended path just because it is there.

## Defensive Insights

- Simple XOR/add/sub and bit-rotation schemes give no real secrecy once an analyst has the code and sample. Do not use them to protect secrets, credentials, or licence data.
- Firmware and media applications should authenticate downloaded or side-loaded data and check its integrity. A simple obfuscation layer does not protect against tampering or content extraction.
- Old embedded code often uses fixed block sizes and unchecked record lengths. A good hardening step is to review command-word parsing for out-of-bounds reads.
- For defenders who study unknown ARM firmware, static extraction plus emulating only the data transformation is safer than running the sample on a phone or an emulator with network access.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [attachments/solve.py](attachments/solve.py) | Python reimplementation of the 16-slot transform and literal-frame extractor |
| [attachments/arm-evidence.txt](attachments/arm-evidence.txt) | Selected ARM disassembly covering table construction, operations, rotation, and block size |
| [attachments/verified-output.txt](attachments/verified-output.txt) | Recorded solver output and re-encoding verification |
| [attachments/SHA256SUMS.txt](attachments/SHA256SUMS.txt) | Hashes of the original challenge files |
| [source/](source/) | Original package, full extracted source tree, and recursively unpacked nested archives; file inventory in [source-manifest.tsv](../source-manifest.tsv) |
| [assets/.gitkeep](assets/.gitkeep) | Placeholder; no image assets were supplied |

The original PGP-encrypted `BadWebble.tar.gz` is published under [source/](source/) (password `drweb`). So are the full extracted package and the decrypted, unpacked `BadWebble.elf`, `BadWebble.enc`, and `BadWebble.mp3`. You can point the Python solver at `source/unpacked/BadWebble_tar_gz/BadWebble.enc`.

## References

- [Siemens Mobile Hacks — SDK repository](https://github.com/siemens-mobile-hacks/sdk)
- [Siemens Mobile Hacks — SWILIB documentation](https://github.com/siemens-mobile-hacks/sdk/blob/master/swilib/README.md)
- [Cybersecurity Elite — THEM?! CTF 2026 write-up collection](https://cybersecurityelite.com/ctf-writeups/themectf-2026-writeup/) (mentioned by the source write-up as related background)
- [ARM architecture reference manuals](https://developer.arm.com/documentation) — background on ARMv4T instruction encoding

## Original Source

- **Original package:** `BadWebble_Writeup_FA/` (source archive `BadWebble_Writeup_FA.zip`; includes `BadWebble_Writeup_FA/writeup-fa.html` and supporting files).
- **Original language:** Persian.
- **Materials used:** `writeup-fa.html`, `solve.py`, `arm-evidence.txt`, `verified-output.txt`, and `SHA256SUMS.txt`.
- **Editorial note:** This is an English rewrite of the source report, made to follow one standard format. Technical values were checked against the preserved solver evidence. Original files are unchanged in the source archive and are published under `source/`, including the encrypted challenge archive and its unpacked binaries.
