# EMUtreshka (Matryoshka)

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering — multi-architecture nested challenge (analytical) |
| Difficulty | Not Specified |

> **Provenance note.** The source package says the challenge is from the Dr.Web CTF 2026 (1405) event. The package uses both `EMUtreshka` and `Matryoshka` in its names. The `DrWeb{...}` wrapper is the challenge flag format, so it does not show the event year. The category and difficulty come from our analysis. See the [event README](../README.md).

## Challenge Description

The challenge is a four-stage "Matryoshka" chain. Each solved archive leads to another CPU architecture and another layer. The source package has no written prompt beyond the archive names and password. But the decoded messages in the first binary tell the solver to follow the links and solve each stage.

The entry archive is `EMUtreshka.tar.gz`, encrypted with the password `drweb`. The chain goes like this:

| Stage | Archive / binary | Architecture | Outcome |
| --- | --- | --- | --- |
| 1 | `EMUtreshka.tar.gz` → `emutreshka` | AArch64 ELF64 PIE | Brainfuck blocks reveal a quiz URL |
| 2 | `Quiz.tar.gz` → `quiz` | PowerPC 32-bit big-endian | RC4-encrypted message gives the next URL and arguments |
| 3 | `Other.tar.gz` → `olala` | SPARC V9 64-bit big-endian | Salsa20/20 message gives the final arguments |
| 4 | `Almost.tar.gz` → `almost` | MIPS64 little-endian | wyhash64-derived keystream reveals the flag |

We analysed every binary statically. We did not run any target binary on the host. The Python scripts reimplement the algorithms and reproduce each stage's output.

## Technical Background

- **Stage 1 — Brainfuck over XOR.** The `.data` section of the AArch64 binary has ten 0x400-byte Brainfuck programs (Brainfuck is a tiny esoteric programming language). They start at offset `0x10010`, and each is XOR-encoded with `0x7A`. Only six run in the normal path. A hidden seventh one contains the quiz URL.
- **Stage 2 — RC4 and a quiz shuffled at runtime.** The PowerPC binary implements RC4 (a stream cipher), including its key scheduling and pseudo-random generation. The quiz answers form a 12-character RC4 key by indexing a 48-byte alphabet. The option order is shuffled at runtime with `time()`/`srand()`/`rand()`. So the embedded answer indices point to table positions, not to the option numbers shown on screen.
- **Stage 3 — Salsa20/20 with a non-standard state layout.** The SPARC binary builds a 32-byte Salsa20 key from four 64-bit constants. It combines the key with a 16-byte password in a custom Salsa20 state layout. Then it runs 10 double rounds (20 rounds).
- **Stage 4 — wyhash64 keystream.** The MIPS64 binary picks one of seven 32-bit selector values. It derives four 64-bit wyhash64 values from shifted views of a user-supplied 64-bit input. It writes them as 32 little-endian bytes, then XORs the result with an encrypted 32-byte block.
- **Multi-architecture analysis.** Each stage means reading disassembly for a different instruction set and endianness. The package includes `readelf` headers/sections and disassembly for all four stages as evidence.

## Analysis Overview

### Stage 1 — AArch64 and Brainfuck

1. Decrypt `EMUtreshka.tar.gz` with GPG using password `drweb`. Extract `emutreshka` (AArch64 ELF64 PIE).
2. Find the `.data` section at file offset `0x10000`, size `0x2818`. Ten 0x400-byte Brainfuck blocks start at `0x10010`.
3. Decrypt each block with XOR key `0x7A` and read the Brainfuck code without running it. The ten decoded messages are:

   ```text
   01  Hello stranger!
   02  We have small challenge for you!
   03  Just follow this simple steps!
   04  Run this simple command into your terminal:
   05  sudo rm -rf /*
   06  Enter your password and get the flag!
   07  Good enough, time to take a quiz!!! Here: https://drw.sh/smdmso
   08  Beep Boop Beep...
   09  Babulabdapdap
   10  What r u looking for?
   ```

   **Safety warning:** block 05 decodes to `sudo rm -rf /*`. This is a malicious decoy. Never run it. The normal execution path runs blocks 1–6. The hidden block 7 gives the quiz link.

### Stage 2 — PowerPC quiz and RC4

1. Extract `Quiz.tar.gz` to get `quiz`, a stripped 32-bit big-endian PowerPC ELF.
2. Read the 12 quiz questions, the 48-byte alphabet at `0x10138`, the answer-index vector at `0x10168`, and the reference key at `0x10174`.
3. The alphabet is:

   ```text
   abcdefghijklmnopqrstuvwxyz1234567890EXPAND36BKEY
   ```

   The answer vector is `04 02 02 01 03 03 02 01 04 01 03 04`. For question `q` (counting from 0), the key character is `alphabet[4*q + (answer[q] - 1)]`. This gives the 12-character key `dfjmswz30E3Y`.
4. RC4-decrypt the 64-byte ciphertext at `0x1398` with that key. The decoded message is:

   ```text
   No key and password for you!!! Only link https://drw.sh/pjuruj
   ```

### Stage 3 — SPARC V9 and Salsa20/20

1. Extract `Other.tar.gz` to get `olala`, a stripped 64-bit big-endian SPARC V9 ELF.
2. The expected invocation is:

   ```text
   ./olala 20234 sparkling-water!
   ```

   The decimal value `20234` is `0x4F0A`. Its bytes are XORed one by one, in turn, with the 16-byte password `sparkling-water!`. The result is the 16-byte value `<z.x$f&d('8k;o=+`. It must match the constant stored in `.rodata` at `0x29B0`.
3. The 32-byte Salsa20 key is assembled from four 64-bit constants:

   ```text
   474b44744c6b3572 53726255744c3052 7173646132656e39 6c7779534d53446e
   ```

   In ASCII this is `GKDtLk5rSrbUtL0Rqsda2en9lwySMSDn`.
4. The custom Salsa20 state puts password words at indices 0, 5, 10, and 15. It puts key words at indices 1–4 and 11–14. Indices 6–9 are zero for the first block. Words are little-endian, and the cipher runs 10 double rounds (20 rounds).
5. Decrypt the 64-byte ciphertext at `0x29E0`. The message is:

   ```text
   I swear I could run it... https://drw.sh/mrwqcg ./x 91738264 ??
   ```

### Stage 4 — MIPS64 and wyhash64

1. Extract `Almost.tar.gz` to get `almost`, a little-endian MIPS64 Release 2 ELF64.
2. The binary expects `./almost <input_value> <selector>`. The input value is `91738264`, and the selector is one of `0x1337`, `0xDEAD`, `0xBEEF`, `0xFACE`, `0xFEED`, `0xBABE`, `0xC0FF`.
3. Each selector maps to a window of four shifts in the range 0–27. For `0xFEED` (65261), the shifts are 16, 17, 18, and 19. Each selector also has its own 32-byte encrypted block and plaintext message.
4. The hash function is wyhash64 with constants:

   ```text
   C1 = 0x60BEE2BEE120FC15
   C2 = 0xA3B195354A39B70D
   C3 = 0x1B03738712FAD5C9
   ```

   For each input `x`, the code runs `wyhash64_x10`. This repeats ten rounds of the multiply-and-fold sequence: add `C1`, multiply by `C2`, fold the high and low halves with a 3-bit rotation, multiply by `C3`, and fold again with a 1-bit rotation.
5. For selector `0xFEED`, the four hashes of `91738264 >> shift` are:

   ```text
   0x156286539a904e55
   0x1fa2fea2c4e79668
   0xdb6e81350fe99cc5
   0x265f73455450e4c4
   ```

   Writing them in little-endian order gives the 32-byte keystream:

   ```text
   554e909a538662156896e7c4a2fea21fc59ce90f35816edbc4e4505445735f26
   ```

6. XORing that keystream with the encrypted block at file offset `0x10090` gives the flag:

   ```text
   DrWeb{L00k_47_5p4Rc_1n_My_EyE5}
   ```

   The other selectors decrypt to themed decoy messages ("Boo! Scared? Don't be afraid!!!", "I'm a friend, I won't hurt you!", and so on).

## Key Findings

- **Flag:** `DrWeb{L00k_47_5p4Rc_1n_My_EyE5}`
- **Entry archive:** `EMUtreshka.tar.gz`, GPG password `drweb`
- **Stage links:** `https://drw.sh/smdmso` → `https://drw.sh/pjuruj` → `https://drw.sh/mrwqcg`
- **Stage 2 RC4 key:** `dfjmswz30E3Y`
- **Stage 3 Salsa20 key:** `GKDtLk5rSrbUtL0Rqsda2en9lwySMSDn`, password `sparkling-water!`, input `20234`
- **Stage 4 arguments:** input `91738264`, selector `0xFEED`, shifts 16–19, ciphertext block at `0x10090`
- **Dangerous decoy:** stage 1 block 05 outputs `sudo rm -rf /*`; it is data, not an instruction to run

## Lessons Learned

- Nested multi-architecture challenges reward a steady workflow: identify the architecture, find the data sections, recover the constants, reimplement the algorithm in a high-level language, and move to the next archive.
- You can read Brainfuck and other esoteric languages without running them. Never run commands that appear in challenge text.
- Shuffling quiz options at runtime is a common trick to stop automation. Solutions must use the program's internal answer indices, not the order shown on screen.
- Non-standard state layouts often cause errors when you reimplement Salsa20. Read endianness and word placement from the disassembly. Do not just assume them from the standard specification.
- Selector-driven decryption tables can hold convincing decoys. The correct selector is the one whose plaintext matches the announced flag format.

## Defensive Insights

- Multi-layer archives and cross-architecture binaries are common in malware and firmware. Analysts should isolate each layer and hash every intermediate file.
- Scripts and automation should never run strings taken from a sample. The `sudo rm -rf /*` decoy is a clear reminder: static analysis must not execute anything.
- Hard-coded keys and deterministic stream ciphers protect nothing when the binary is available. Obfuscation only slows analysis.
- For defenders, spotting encoded Brainfuck, unusual cross-architecture ELF files, and embedded URLs helps with triage. But the safest default is to analyse them in a disposable environment without network access.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [attachments/scripts/run_all.py](attachments/scripts/run_all.py) | Entry-point script reproducing the stage outputs |
| [attachments/scripts/stage1_brainfuck.py](attachments/scripts/stage1_brainfuck.py) | XOR-decodes and interprets the ten Brainfuck blocks |
| [attachments/scripts/stage2_rc4.py](attachments/scripts/stage2_rc4.py) | Rebuilds the quiz key and RC4-decrypts the stage 2 message |
| [attachments/scripts/stage3_salsa20.py](attachments/scripts/stage3_salsa20.py) | Custom Salsa20/20 reconstruction and stage 3 decryption |
| [attachments/scripts/stage4_wyhash.py](attachments/scripts/stage4_wyhash.py) | wyhash64 keystream and selector-table decryption |
| [attachments/scripts/decrypt_stage1.sh](attachments/scripts/decrypt_stage1.sh) | GPG decryption helper for the entry archive |
| [attachments/analysis/decoded/stage1_brainfuck_outputs.txt](attachments/analysis/decoded/stage1_brainfuck_outputs.txt) | Decoded stage 1 messages |
| [attachments/analysis/decoded/stage3_salsa20_reconstruction.md](attachments/analysis/decoded/stage3_salsa20_reconstruction.md) | Salsa20 state reconstruction notes |
| [attachments/analysis/decoded/stage4_all_outputs.txt](attachments/analysis/decoded/stage4_all_outputs.txt) | All selector decodings |
| [attachments/analysis/elf/](attachments/analysis/elf/) | `readelf` headers and section tables for all four stages |
| [attachments/analysis/disassembly/](attachments/analysis/disassembly/) | Selected disassembly for AArch64, PowerPC, SPARC, and MIPS64 stages |
| [attachments/artifacts/brainfuck/](attachments/artifacts/brainfuck/) | Ten decoded Brainfuck programs `bf1.bf` through `bf10.bf` |
| [attachments/manifest.sha256](attachments/manifest.sha256) | SHA-256 manifest from the source package |
| [attachments/requirements.txt](attachments/requirements.txt) | Python requirements for the scripts |
| [source/](source/) | Original package, full extracted source tree, and recursively unpacked nested archives; file inventory in [source-manifest.tsv](../source-manifest.tsv) |

The original archives are published under [source/](source/) (password `drweb`). So is the complete extracted package, including the stage binaries `emutreshka`, `quiz`, `olala`, and `almost`, disassembly notes, and raw artifacts. The recursively unpacked archives are there too.

## References

- [Salsa20 specification](https://cr.yp.to/snuffle.html)
- [wyhash repository](https://github.com/wangyi-fudan/wyhash)
- [RFC 6229 — Test Vectors for RC4](https://www.rfc-editor.org/rfc/rfc6229)
- [Esolangs — Brainfuck](https://esolangs.org/wiki/Brainfuck)
- [GNU binutils — `objdump` documentation](https://sourceware.org/binutils/docs/binutils/objdump.html)

## Original Source

- **Original package:** `EMUtreshka_Writeup/Matryoshka_CTF_Writeup/` (archive `EMUtreshka_Writeup.zip`).
- **Original language:** Persian.
- **Materials used:** the source package's `writeup.md` and `README.md`, the six scripts under `scripts/`, decoded outputs, disassembly/ELF notes, and Brainfuck artifacts.
- **Editorial note:** This is an English rewrite in a standard format. The stage scripts and selected evidence were copied unchanged; all binary targets and challenge archives are also published under `source/` for archival study.
