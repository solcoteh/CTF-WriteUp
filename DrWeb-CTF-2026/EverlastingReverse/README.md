# EverlastingReverse

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering — Godot 4.3 PCK and GDScript (analytical) |
| Difficulty | Not Specified |

> **Provenance note.** The source package says the challenge is from the Dr.Web CTF 2026 (1405) event. The `DrWeb2024{...}` wrapper is the challenge flag format, so it does not show the event year. The category and difficulty come from our analysis. See the [event README](../README.md).

## Challenge Description

The archive `EverlastingReverse.rar` is protected with the password `drweb`. It holds two files:

| File | Size | Description |
| --- | ---: | --- |
| `game.exe` | 17,794,560 bytes | Godot game executable, packed with an NRV2E/UCL loader |
| `game.pck` | 848,256 bytes | Godot resource pack with an encrypted directory |

The package has no formal written prompt beyond the archive password and the target files. To recover the flag, we must unpack the executable, decrypt the PCK directory, extract 88 Godot resources, decompile the GDScript bytecode, and reverse the ChaCha20 flag check. The flag format is `DrWeb2024{...}`.

## Technical Background

- **NRV2E/UCL decompression.** `game.exe` is packed with an NRV2E bitstream. The loader decompresses from file offset `0x21d` to RVA `0x1000`. It maps the `0x200`-byte PE header, fills the gap with zeros, and stops at an end marker.
- **Godot 4.3 PCK format.** `game.pck` begins with `GDPC`, PCK version 2, engine version 4.3.0, and the directory-encryption flag `0x00000001`. The directory is encrypted with AES-256-CFB. The IV is stored in the header.
- **GDSC binary scripts.** The recovered GDScript files use the GDSC container, with tokenizer version 100 and Zstandard compression. Identifiers are stored as UTF-32LE code points XORed with `0xB6`. We must rebuild the token structure to get readable source.
- **ChaCha20 (RFC 7539/IETF).** The flag check uses these settings: a 32-byte key, a 12-byte nonce, counter 1, 20 rounds, little-endian state words, and a 64-byte keystream block.
- **In-engine key derivation.** The key and nonce are not stored as literal values. The code builds them from Godot node names with `substr` slicing.

## Analysis Overview

1. **Extract and fingerprint the archive.** `EverlastingReverse.rar` (password `drweb`) gives `game.exe` and `game.pck`. We did not run any target executable. All steps below are static.

2. **Unpack the NRV2E executable.** The executable payload starts at file offset `0x21d`. We use the NRV2E decompressor in [attachments/tools/unpack_nrv2e.py](attachments/tools/unpack_nrv2e.py). It expands 17,781,240 compressed bytes to 65,082,737 bytes, with SHA-256 `3dc9f4baaef7f8b48000ca971ca629d553629015b0691d1038690a3e9a34650a`. We then scan the decompressed image for cryptographic material.

3. **Parse the PCK header.** The values are recorded in [attachments/evidence/pck_header.txt](attachments/evidence/pck_header.txt):

   | Field | Value |
   | --- | --- |
   | Magic | `GDPC` |
   | PCK version | 2 |
   | Engine version | 4.3.0 |
   | Flags | `0x00000001` (encrypted directory) |
   | File base | `0x1fb0` (8112) |
   | File count | 88 |
   | Directory plaintext length | `0x1f18` (7960) |
   | Directory MD5 | `45dc9a53fd08926f64b10e3d244b3948` |
   | Directory IV | `66229c5a425d3380f96ec1e88a82b4b4` |
   | Directory ciphertext start | `0x8c` |

4. **Recover the PCK directory key.** The encrypted blob starts at offset `0x64`. It holds the file count, the directory MD5, the plaintext length, the IV, and the AES-256-CFB ciphertext. We scanned the unpacked executable in 32-byte windows. We looked for the known plaintext that begins with `58 00 00 00 72 65 73 3a 2f 2f 2e 67 6f 64 6f 74` (path length 88 followed by `res://.godot`). There was exactly one hit, at executable offset `0x3ad6d50`:

   ```text
   key = ecbb01ac54f2cdf7eb22c2c9545c3c8a061b5ac049a8d8e1634293f84431d7fd
   ```

   This is recorded in [attachments/evidence/key_scan.txt](attachments/evidence/key_scan.txt). We decrypt the directory with this key and the header IV. The MD5 of the resulting plaintext directory matches the stored value.

5. **Extract all PCK entries.** Each directory entry stores `path_length` (u32), the path padded to 4-byte alignment, `offset` (u64), `size` (u64), an MD5 digest (16 bytes), and `flags` (u32). The absolute file offset is `file_base + entry.offset`. We extracted all 88 files, and all 88 per-file MD5 checks passed ([attachments/evidence/verification.txt](attachments/evidence/verification.txt)).

6. **Decompile the GDScript bytecode.** The recovered scripts include `main.gdc`, `NCrypt/Cipher/CHACHA.gdc`, `NCrypt/Cipher/ARCFOUR.gdc`, `NCrypt/Hash/SHA256.gdc`, `NCrypt/Hash/HMACSHA256.gdc`, `NCrypt/Hash/SIPHASH.gdc`, `NCrypt/PRNG/CSPRNG.gdc`, and `project.binary`. The tokenizer in [attachments/tools/decompile_gdsc.py](attachments/tools/decompile_gdsc.py) rebuilds readable `.gd` files from the GDSC token stream. Formatting and comments may not match the original developer source exactly, but identifiers and expressions are preserved.

7. **Recover the key and nonce from node names.** The reconstructed [main.gd](attachments/recovered_scripts/main.gd) builds the key from slices of node names:

   ```text
   k = female_pose_1.name.substr(4,4)
     + female_pose_2.name.substr(3,5)
     + "_"
     + spider_sprite.name
     + female_pose_3.name.substr(3,9)
     + game_over.get_parent().name.substr(5,7)
   ```

   With node names `fem_base`, `fem_cool`, `spider`, `fem_thinking`, and parent `whole_screen`, the 32-byte key is:

   ```text
   base_cool_spider_thinking_screen
   ```

   The 12-byte nonce is built in a similar way:

   ```text
   nonce = bg_2.name.substr(2,5) + "_" + spider_sprite.name
   ```

   Node `bg_2` is `BgBlack`. So we get `Black` + `_` + `spider` = `Black_spider`.

8. **Decrypt the flag.** The ciphertext hex from `main.gd` is:

   ```text
   87c4bfe9734d256763a652158db975914b9be5421d5ae069e58a5ceb4cabccbda8
   ```

   We run ChaCha20 with the recovered 32-byte key, 12-byte nonce, counter 1, and 20 rounds. See [attachments/recovered_scripts/NCrypt/Cipher/CHACHA.gd](attachments/recovered_scripts/NCrypt/Cipher/CHACHA.gd) and [attachments/tools/solve_flag.py](attachments/tools/solve_flag.py). The result is:

   ```text
   DrWeb2024{Pr4153_7h3_50uRc3_c0D3}
   ```

## Key Findings

- **Flag:** `DrWeb2024{Pr4153_7h3_50uRc3_c0D3}` (leetspeak for "Praise the source code", which fits the challenge's source-code theme)
- **PCK AES-256-CFB key:** `ecbb01ac54f2cdf7eb22c2c9545c3c8a061b5ac049a8d8e1634293f84431d7fd`
- **Directory integrity:** stored and computed MD5 `45dc9a53fd08926f64b10e3d244b3948` match
- **Extraction verification:** 88/88 files extracted; all per-file MD5 checks passed
- **ChaCha20 key:** `base_cool_spider_thinking_screen` (32 ASCII bytes)
- **ChaCha20 nonce:** `Black_spider` (12 ASCII bytes); counter 1, 20 rounds
- **Executable unpacking:** NRV2E output 65,082,737 bytes, SHA-256 `3dc9f4baaef7f8b48000ca971ca629d553629015b0691d1038690a3e9a34650a`

## Lessons Learned

- Modern game engines often keep important logic in script bytecode, not native code. Godot PCK extraction plus GDSC decompilation reveals the original high-level validation logic.
- When a known plaintext structure exists, encryption keys embedded in a packed executable can be found quickly. The PCK directory's leading path-length and `res://` prefix were a strong oracle (a strong way to check a guess).
- Directory and per-file hashes inside a container are useful checks. Checking all of them prevents a silent partial recovery.
- Keys built from node names show that "no literal key in the binary" does not mean the key is cryptographically protected.
- Rebuilt script formatting may differ from the original. The exact names, indices, and constants in the expressions must still be checked against the bytecode.

## Defensive Insights

- Packing an executable and encrypting a resource directory makes casual asset extraction harder. But it does not protect secrets if the decryption key can be recovered from the executable.
- Do not embed flag-checking material, licence keys, or confidential assets in client-side game packages. If the client can derive a key, the analyst can get it too.
- For game developers, code-signing and integrity checks can help detect tampering. But they must not replace server-side validation of sensitive logic.
- Defenders who analyse packed games should combine generic unpacking (NRV2E, UPX, etc.) with format-aware PCK extraction and script-token decompilation. They should hash every intermediate file.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [attachments/tools/unpack_nrv2e.py](attachments/tools/unpack_nrv2e.py) | NRV2E decompressor for `game.exe` |
| [attachments/tools/scan_pck_key.c](attachments/tools/scan_pck_key.c) | Known-plaintext scanner that locates the AES key |
| [attachments/tools/decrypt_pck.py](attachments/tools/decrypt_pck.py) | PCK directory decryptor and 88-file extractor |
| [attachments/tools/decompile_gdsc.py](attachments/tools/decompile_gdsc.py) | GDSC tokenizer/decompiler |
| [attachments/tools/solve_flag.py](attachments/tools/solve_flag.py) | ChaCha20 flag decryption script |
| [attachments/tools/run_all.sh](attachments/tools/run_all.sh) | End-to-end reproduction helper |
| [attachments/evidence/pck_header.txt](attachments/evidence/pck_header.txt) | PCK header fields and recovered AES key |
| [attachments/evidence/key_scan.txt](attachments/evidence/key_scan.txt) | Key-scan command, hit, and known plaintext |
| [attachments/evidence/verification.txt](attachments/evidence/verification.txt) | Sizes, hashes, MD5 checks, ChaCha20 parameters, and flag |
| [attachments/evidence/project_manifest.txt](attachments/evidence/project_manifest.txt) | Manifest of the 88 recovered project files |
| [attachments/evidence/archive_listing.txt](attachments/evidence/archive_listing.txt) | RAR archive listing |
| [attachments/evidence/SHA256SUMS.txt](attachments/evidence/SHA256SUMS.txt) | Hashes of extracted artifacts |
| [attachments/recovered_scripts/main.gd](attachments/recovered_scripts/main.gd) | Reconstructed main GDScript containing key/nonce derivation and ciphertext |
| [attachments/recovered_scripts/NCrypt/](attachments/recovered_scripts/NCrypt/) | Reconstructed NCrypt cipher, hash, and PRNG scripts |
| [source/](source/) | Original package, full extracted source tree, and recursively unpacked nested archives; file inventory in [source-manifest.tsv](../source-manifest.tsv) |

The original `EverlastingReverse.rar` is published under [source/](source/). So is the complete extracted package: `game.exe`, `game.pck`, the recovered project tree with `.gdc` bytecode, imported textures, and assets. The unpacked `EverlastingReverse.rar` contents are there too. The recovered `.gd` scripts are also included as text evidence. Their formatting is rebuilt from tokens.

## References

- [Godot 4.3 — GDScript tokenizer header](https://github.com/godotengine/godot/blob/4.3/modules/gdscript/gdscript_tokenizer.h)
- [Godot 4.3 — GDScript tokenizer buffer](https://github.com/godotengine/godot/blob/4.3/modules/gdscript/gdscript_tokenizer_buffer.cpp)
- [UCL `n2e_d.c` reference decompressor](https://github.com/korczis/ucl/blob/master/src/n2e_d.c)
- [Reverse Engineering Wiki — GDScript binary tokens](https://reverseengineering.wiki/index.php/Format:GDScript_binary_tokens)
- [Reverse Engineering Wiki — Godot PCK](https://reverseengineering.wiki/index.php/Format:Godot_PCK)
- [RFC 7539 — ChaCha20 and Poly1305 for IETF Protocols](https://www.rfc-editor.org/rfc/rfc7539)

## Original Source

- **Original package:** `EverlastingReverse_Solution/EverlastingReverse_Writeup/` (source archive `EverlastingReverse_Solution.zip`).
- **Original language:** Persian.
- **Materials used:** `README.md`, `tools/` scripts, `evidence/` files, and recovered GDScript sources under `project_recovered/`.
- **Editorial note:** This is an English rewrite in a standard format. All scripts and selected evidence were copied unchanged. Binary artifacts and the complete recovered game tree from the source package are also published under `source/`.
