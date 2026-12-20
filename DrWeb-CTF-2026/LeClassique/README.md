# LeClassique

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering — Android/Lua crackme and classical cipher (analytical) |
| Difficulty | Not Specified |

> **Provenance note.** The source package dates the challenge to the Dr.Web CTF 2026 (1405) event window. The `DrWeb2024{...}` wrapper is the challenge flag format and is not evidence of the event year. Category and difficulty are analytical. See the [event README](../README.md).

## Challenge Description

The challenge begins with `LeClassique.zip`, a WinZip AES-256 archive protected with the password `drweb`. Decrypting it yields `app-release.apk`, an Android application labelled **"Crack Me DrWeb2024"**. The source analysis records the hint that "everything here is classic", pointing toward a classical cipher rather than modern cryptography.

The objective is to determine the password expected by the app and recover the flag from the encrypted success-message fragments. The flag format is `DrWeb2024{...}`. The APK and Lua binaries were analysed statically; the Android app was not installed or executed.

## Technical Background

- **WinZip AES.** The outer ZIP uses compression method 99 (WinZip AES), AE-2 authentication, AES-256, and DEFLATE as the underlying compression method.
- **Android package and DEX.** The APK contains the Lua-based AndroLua runtime (`s.bespalov.androlua`) and a large `classes.dex`. Java code invokes a Lua script through `require('import')` and `ctf.check(...)`, with a custom Lua loader that resolves `assets/import.lua`.
- **Lua 5.3.3 via `libluajava.so`.** The APK ships native Lua libraries for `armeabi-v7a` and `x86`. The script asset is an XXTEA-encrypted Lua 5.3 chunk; the native `LoadString` in `libluajava.so` performs an extra affine transformation on short strings that end with an `@` sentinel.
- **XXTEA asset encryption.** `assets/import.lua` is `body || 16-byte key || 0xBB`. The body is decrypted with XXTEA, using the native build's arithmetic (signed) right shifts in the MX function.
- **Affine cipher.** The string loader applies `P = (19C + 4) mod 26` to letters and `P = (C + 2) mod 10` to digits, so the encryption is `C = (11P + 8) mod 26` / `C = (P - 2) mod 10`. A backtick (`0x60`) is decoded as a space. The `@` is a per-string sentinel that is stripped before decoding, not a group separator in the plaintext.

## Analysis Overview

1. **Decrypt the outer archive.** `LeClassique.zip` is a WinZip AES archive. Using the password `drweb` and the script [attachments/scripts/extract_outer_zip.py](attachments/scripts/extract_outer_zip.py) yields `app-release.apk` (10,154,248 bytes, SHA-256 `f02f18f9...`; the original ZIP hash is `e119ec9d...`). Archive metadata is recorded in [attachments/evidence/apk_metadata.txt](attachments/evidence/apk_metadata.txt).

2. **Inventory the APK.** The APK has 847 entries. Key metadata:

   | Field | Value |
   | --- | --- |
   | Package | `s.bespalov.androlua` |
   | Main activity | `s.bespalov.androlua.MainActivity` |
   | Application label | `Crack Me DrWeb2024` |
   | Version | `1.0` (versionCode 1) |
   | minSdk / targetSdk | 28 / 34 |
   | `classes.dex` | 8,265,924 bytes, SHA-256 `ec9b2897...` |
   | `assets/import.lua` | 3,301 bytes, SHA-256 `b4221b58...` |

   The APK inventory and file hashes are preserved in [attachments/evidence/apk_metadata.txt](attachments/evidence/apk_metadata.txt) and [attachments/evidence/bundle_files.sha256](attachments/evidence/bundle_files.sha256). The raw asset is published at `source/extracted/LeClassique_CTF_Writeup/LeClassique_Writeup/evidence/import.lua.bin` and inside `source/unpacked/LeClassique_zip/app-release.apk` as `assets/import.lua`.

3. **Inspect the DEX entry point.** `MainActivity.onClick` constructs the Lua call `ctf = require('import'); ctf.check('<USER_INPUT>')` and evaluates it with `evalLua`. `initLua` creates the Lua state, and the custom loader `MainActivity$2.execute` appends `.lua`, reads the requested asset, and supplies it to Lua. This resolves the entry script to `assets/import.lua`. Relevant findings are summarised in [attachments/evidence/dex_inspection.txt](attachments/evidence/dex_inspection.txt) and [attachments/evidence/recovered_strings.txt](attachments/evidence/recovered_strings.txt).

4. **Decrypt the script asset.** `assets/import.lua` is not plaintext Lua and not standard bytecode: it is an XXTEA ciphertext with a 17-byte trailer. The last byte is `0xBB`, the preceding 16 bytes are the XXTEA key (`633d0abb362c733f3686fa8a124d6fe2` for this asset), and everything before the trailer is the encrypted body. The native implementation uses arithmetic right shifts on signed 32-bit words in its MX step; using logical shifts does not produce a valid result. Decryption yields 3,284 bytes whose final little-endian `uint32` is the chunk length (3,279); the chunk starts with `1b 4c 75 61` and has SHA-256 `86a60cb5f78427e157644162eeadce4b917b9faf227d4f333b716af4ac979be6`. The decoder is [attachments/scripts/xxtea_decode.py](attachments/scripts/xxtea_decode.py).

5. **Parse the custom Lua 5.3 chunk.** The chunk is Lua 5.3.3 bytecode with a stock 33-byte header (`1b4c7561 53 00`, `19 93 0d 0a 1a 0a`, sizes `04 04 04 08 08`, `LUAC_INT` `0x5678`, `LUAC_NUM` `370.5`), followed by the `nupvalues` byte of `luaU_undump` and the ordinary proto dump from `lundump.c`. Parsing consumes all 3,279 bytes and yields 15 protos and 403 instructions. The opcode order was read from the native `luaP_opnames` table at virtual address `0x4A600` of `libluajava_x86.so` and is exactly the stock 5.3.3 order (`MOVE` … `EXTRAARG`). The parser/disassembler is [attachments/scripts/luac53_custom.py](attachments/scripts/luac53_custom.py).

6. **Reverse the native string loader.** `LoadString` at `0x2D0C0` reads a size byte (or `0xFF` followed by a `size_t`). A size of zero is `NULL`; otherwise the content length is `size - 1`. Short content (length at most 40) whose final byte is `@` is passed to the affine decoder at `0x2CF80` with the sentinel removed; everything else is interned verbatim. The decoder computes the modular inverse of 11 (which is 19) and maps letters with `P = (19C + 4) mod 26`, digits with `P = (C + 2) mod 10`, and `0x60` to a space. The disassembly is preserved in [attachments/evidence/native_string_loader.asm](attachments/evidence/native_string_loader.asm). Examples of the decode: `yjnsvw@` → `string`, the 36-byte error string → `Invalid input: expected a string.`, and `difi.zivw.nalzaej.Innim@` → `java.lang.reflect.Array`.

7. **Recover the expected input.** The main chunk loads eight ciphertext constants `K23`–`K26` and `K35`–`K38`, and the `CLOSURE` at main instruction index 71 (pc `0x48`) binds them as upvalues `U2`–`U9` of `main.12`. After the sentinel decode they are `O5OI`, `FCBX`, `63BE`, `3VUI`, `4T89`, `PTNN`, `6PFV`, `8MRM`, so the expected input is:

   ```text
   O5OIFCBX63BE3VUI4T89PTNN6PFV8MRM
   ```

8. **Decrypt the flag fragments.** `main.12` checks that the argument is a string, compares it with the concatenation `U2..U9`, and prints either the success fragments `U10`–`U13` or the failure fragments `U14`–`U17`. `K27`–`K30` decode to `DrWe`, `b202`, `4{5CQ`, `7V4}`; `K31`–`K34` decode to `Wron`, `g pa`, `sswo`, `rd`. Concatenating the success fragments yields the flag.

9. **Verify end to end.** [attachments/scripts/solve.py](attachments/scripts/solve.py) decrypts the asset from the APK, parses the chunk, asserts the asset and bytecode hashes, the proto/instruction counts, every sentinel string and its affine round trip, and the closure upvalue bindings, and then derives the password and flag. A summary is recorded in [attachments/evidence/reconstruction.json](attachments/evidence/reconstruction.json).

## Key Findings

- **Flag:** `DrWeb2024{5CQ7V4}`
- **Expected app input:** `O5OIFCBX63BE3VUI4T89PTNN6PFV8MRM`
- **Encryption:** affine cipher `C = (11P + 8) mod 26`; digits `C = (P - 2) mod 10`
- **Decryption:** `P = (19C + 4) mod 26`; digits `P = (C + 2) mod 10`; `0x60` → space
- **Asset format:** XXTEA body + 16-byte key + `0xBB`; decrypted chunk 3,279 bytes, SHA-256 `86a60cb5...979be6`
- **Bytecode:** Lua 5.3.3, 15 protos, 403 instructions, stock opcode order
- **String rule:** short strings (at most 40 bytes) ending in `@` are affine-decoded at load time with the sentinel stripped
- **APK identity:** `s.bespalov.androlua`, label `Crack Me DrWeb2024`, versionName 1.0, versionCode 1, minSdk 28, targetSdk 34
- **Script verification:** `solve.py` asserts the flag and performs per-character round-trip re-encoding of every decoded string.

## Lessons Learned

- "Classic" hints in reverse-engineering challenges often point to textbook ciphers; recovering the parameters from a single plaintext/ciphertext pair can unlock the rest of the logic.
- Android apps built on embedded scripting runtimes hide their real checks in Lua assets rather than DEX code. The DEX layer may only show how the script is loaded and invoked.
- A "custom" bytecode format can be stock Lua with one changed loader routine. Diffing against the upstream `lundump.c` and reading the opcode-name table out of the binary is more reliable than guessing an opcode mapping.
- A trailing marker such as `@` may be a per-string sentinel consumed by the loader rather than a separator in the plaintext. The disassembly, not the apparent structure of the decoded text, decides.
- Validate every layer with hashes and round trips: XXTEA length word, Lua header, full-buffer consumption, affine re-encoding, and closure upvalue bindings.

## Defensive Insights

- Client-side Android checks and secrets can be recovered through static analysis. Sensitive validation or licence logic should run on a server or be protected by a proper cryptographic protocol, not by a classical cipher embedded in an app.
- Obfuscating a Lua asset without reproducible tooling does not prevent analysis; strings, call sites, and success messages still expose the design.
- For mobile malware or crackme triage, combining APK inventory, DEX inspection, native library review, and asset hashing gives a complete picture without executing the app.
- Disabling or monitoring dynamic code loading and embedded interpreters in production Android apps reduces the attack surface for repackaging and script injection.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [attachments/scripts/xxtea_decode.py](attachments/scripts/xxtea_decode.py) | XXTEA asset decoder with the native signed-shift MX step |
| [attachments/scripts/luac53_custom.py](attachments/scripts/luac53_custom.py) | Custom Lua 5.3 chunk parser, sentinel decoder and disassembler |
| [attachments/scripts/solve.py](attachments/scripts/solve.py) | End-to-end solver with hash, count, round-trip and upvalue assertions |
| [attachments/scripts/affine_decode.py](attachments/scripts/affine_decode.py) | Standalone affine/digit decoder and round-trip verifier |
| [attachments/scripts/extract_outer_zip.py](attachments/scripts/extract_outer_zip.py) | WinZip AES extractor for `LeClassique.zip` |
| [attachments/scripts/apk_inventory.py](attachments/scripts/apk_inventory.py) | APK inventory and metadata extraction |
| [attachments/scripts/dex_inspect.py](attachments/scripts/dex_inspect.py) | DEX inspection helper |
| [attachments/evidence/native_string_loader.asm](attachments/evidence/native_string_loader.asm) | Disassembly of the affine decoder (`0x2CF80`) and `LoadString` (`0x2D0C0`) |
| [attachments/evidence/reconstruction.json](attachments/evidence/reconstruction.json) | Hashes, counts, sentinel strings, password and flag from `solve.py` |
| [attachments/evidence/apk_metadata.txt](attachments/evidence/apk_metadata.txt) | APK manifest metadata and summary |
| [attachments/evidence/dex_inspection.txt](attachments/evidence/dex_inspection.txt) | DEX call-site and loader findings |
| [attachments/evidence/recovered_strings.txt](attachments/evidence/recovered_strings.txt) | Recovered validation and success-output fragments |
| [attachments/evidence/bundle_files.sha256](attachments/evidence/bundle_files.sha256) | SHA-256 hashes of key APK members |
| [attachments/requirements.txt](attachments/requirements.txt) | Python requirements for the scripts |
| [source/](source/) | Original package, full extracted source tree, and recursively unpacked nested archives; file inventory in [source-manifest.tsv](../source-manifest.tsv) |
| [assets/.gitkeep](assets/.gitkeep) | Placeholder; the challenge supplied no image assets |

The original `LeClassique.zip`, the complete extracted package (including `app-release.apk` with `classes.dex`, native libraries, and the raw `assets/import.lua` asset), and the unpacked APK are published under [source/](source/) (password `drweb`).

## References

- [PKWARE — APPNOTE.TXT (ZIP specification, WinZip AES)](https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT)
- [Android Developers — DEX file format](https://source.android.com/docs/core/runtime/dex-format)
- [Lua 5.3 Reference Manual](https://www.lua.org/manual/5.3/)
- [Lua 5.3.3 source (`lundump.c`)](https://www.lua.org/source/5.3/lundump.c.html)
- [Wikipedia — Affine cipher](https://en.wikipedia.org/wiki/Affine_cipher)
- [Wikipedia — XXTEA](https://en.wikipedia.org/wiki/XXTEA)

## Original Source

- **Original package:** `LeClassique_CTF_Writeup/LeClassique_Writeup/` (source archive `LeClassique_CTF_Writeup.zip`).
- **Original language:** Persian.
- **Materials used:** `LeClassique_Writeup.md`, scripts, evidence files, and `requirements.txt`.
- **Editorial note:** This is a standardized English rewrite. The source analysis left the Lua asset encoding unresolved and did not assert XXTEA; this write-up completes that work by decrypting the asset with XXTEA, parsing the custom Lua chunk, and verifying the native sentinel decoder. The original files remain unchanged in the source archive; binaries and archives are published under `source/` for archival study.
