# LeClassique

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering — Android/Lua crackme and classical cipher (analytical) |
| Difficulty | Not Specified |

> **Provenance note.** The source package says this challenge belongs to the Dr.Web CTF 2026 (1405) event. The `DrWeb2024{...}` wrapper is just the flag format for the challenge. It does not prove the event year. The category and difficulty come from our own analysis. See the [event README](../README.md).

## Challenge Description

The challenge starts with `LeClassique.zip`. It is a WinZip AES-256 archive, and its password is `drweb`. When you decrypt it, you get `app-release.apk`. This is an Android app labelled **"Crack Me DrWeb2024"**. The source analysis records a hint: "everything here is classic". This points to a classical cipher, not modern cryptography.

Your goal is to find the password the app expects. Then you recover the flag from the encrypted success-message fragments. The flag format is `DrWeb2024{...}`. We studied the APK and the Lua binaries without running them. The Android app was not installed or executed.

## Technical Background

- **WinZip AES.** The outer ZIP file uses compression method 99 (WinZip AES). It uses AE-2 authentication and AES-256. Under that, the real compression method is DEFLATE.
- **Android package and DEX.** The APK contains the AndroLua runtime, which is based on Lua (`s.bespalov.androlua`), and a large `classes.dex`. Java code calls a Lua script with `require('import')` and `ctf.check(...)`. A custom Lua loader finds `assets/import.lua`.
- **Lua 5.3.3 via `libluajava.so`.** The APK includes native Lua libraries for `armeabi-v7a` and `x86`. The script asset is a Lua 5.3 chunk (a piece of compiled Lua code) encrypted with XXTEA. In `libluajava.so`, the native `LoadString` function does one more affine transformation on short strings that end with an `@` sentinel.
- **XXTEA asset encryption.** `assets/import.lua` has this layout: `body || 16-byte key || 0xBB`. The body is decrypted with XXTEA. This uses the native build's arithmetic (signed) right shifts in the MX function.
- **Affine cipher.** This is a classical cipher that changes each letter with a math formula. The string loader applies `P = (19C + 4) mod 26` to letters and `P = (C + 2) mod 10` to digits. So the encryption is `C = (11P + 8) mod 26` / `C = (P - 2) mod 10`. A backtick (`0x60`) is decoded as a space. The `@` is a sentinel for each string. It is removed before decoding. It is not a group separator in the plaintext.

## Analysis Overview

1. **Decrypt the outer archive.** `LeClassique.zip` is a WinZip AES archive. Use the password `drweb` and the script [attachments/scripts/extract_outer_zip.py](attachments/scripts/extract_outer_zip.py). This gives `app-release.apk` (10,154,248 bytes, SHA-256 `f02f18f9...`; the original ZIP hash is `e119ec9d...`). Archive metadata is recorded in [attachments/evidence/apk_metadata.txt](attachments/evidence/apk_metadata.txt).

2. **List the APK contents.** The APK has 847 entries. Here are the key details:

   | Field | Value |
   | --- | --- |
   | Package | `s.bespalov.androlua` |
   | Main activity | `s.bespalov.androlua.MainActivity` |
   | Application label | `Crack Me DrWeb2024` |
   | Version | `1.0` (versionCode 1) |
   | minSdk / targetSdk | 28 / 34 |
   | `classes.dex` | 8,265,924 bytes, SHA-256 `ec9b2897...` |
   | `assets/import.lua` | 3,301 bytes, SHA-256 `b4221b58...` |

   The APK inventory and file hashes are saved in [attachments/evidence/apk_metadata.txt](attachments/evidence/apk_metadata.txt) and [attachments/evidence/bundle_files.sha256](attachments/evidence/bundle_files.sha256). The raw asset is published at `source/extracted/LeClassique_CTF_Writeup/LeClassique_Writeup/evidence/import.lua.bin`. It is also inside `source/unpacked/LeClassique_zip/app-release.apk` as `assets/import.lua`.

3. **Look at the DEX entry point.** `MainActivity.onClick` builds the Lua call `ctf = require('import'); ctf.check('<USER_INPUT>')` and runs it with `evalLua`. `initLua` creates the Lua state. The custom loader `MainActivity$2.execute` adds `.lua` to the name, reads the requested asset, and gives it to Lua. So the entry script is `assets/import.lua`. Relevant findings are summarised in [attachments/evidence/dex_inspection.txt](attachments/evidence/dex_inspection.txt) and [attachments/evidence/recovered_strings.txt](attachments/evidence/recovered_strings.txt).

4. **Decrypt the script asset.** `assets/import.lua` is not plain Lua text, and it is not standard bytecode. It is XXTEA ciphertext with a 17-byte trailer. The last byte is `0xBB`. The 16 bytes before it are the XXTEA key (`633d0abb362c733f3686fa8a124d6fe2` for this asset). Everything before the trailer is the encrypted body. The native code uses arithmetic right shifts on signed 32-bit words in its MX step. Logical shifts do not give a valid result. Decryption gives 3,284 bytes. Their final little-endian `uint32` is the chunk length (3,279). The chunk starts with `1b 4c 75 61` and has SHA-256 `86a60cb5f78427e157644162eeadce4b917b9faf227d4f333b716af4ac979be6`. The decoder is [attachments/scripts/xxtea_decode.py](attachments/scripts/xxtea_decode.py).

5. **Parse the custom Lua 5.3 chunk.** The chunk is Lua 5.3.3 bytecode. It has a standard 33-byte header (`1b4c7561 53 00`, `19 93 0d 0a 1a 0a`, sizes `04 04 04 08 08`, `LUAC_INT` `0x5678`, `LUAC_NUM` `370.5`). After the header come the `nupvalues` byte of `luaU_undump` and the normal proto dump from `lundump.c`. Parsing reads all 3,279 bytes and gives 15 protos and 403 instructions. The opcode order comes from the native `luaP_opnames` table at virtual address `0x4A600` of `libluajava_x86.so`. It is exactly the standard 5.3.3 order (`MOVE` … `EXTRAARG`). The parser/disassembler is [attachments/scripts/luac53_custom.py](attachments/scripts/luac53_custom.py).

6. **Reverse the native string loader.** `LoadString` at `0x2D0C0` reads a size byte (or `0xFF` followed by a `size_t`). A size of zero means `NULL`. Otherwise the content length is `size - 1`. Short content (length at most 40) with a final byte of `@` goes to the affine decoder at `0x2CF80`, with the sentinel removed. Everything else is interned, that is, stored unchanged. The decoder computes the modular inverse of 11 (which is 19). It maps letters with `P = (19C + 4) mod 26`, digits with `P = (C + 2) mod 10`, and `0x60` to a space. The disassembly is saved in [attachments/evidence/native_string_loader.asm](attachments/evidence/native_string_loader.asm). Decode examples: `yjnsvw@` → `string`, the 36-byte error string → `Invalid input: expected a string.`, and `difi.zivw.nalzaej.Innim@` → `java.lang.reflect.Array`.

7. **Recover the expected input.** The main chunk loads eight ciphertext constants, `K23`–`K26` and `K35`–`K38`. The `CLOSURE` at main instruction index 71 (pc `0x48`) binds them as upvalues `U2`–`U9` of `main.12`. After the sentinel decode they are `O5OI`, `FCBX`, `63BE`, `3VUI`, `4T89`, `PTNN`, `6PFV`, `8MRM`. So the expected input is:

   ```text
   O5OIFCBX63BE3VUI4T89PTNN6PFV8MRM
   ```

8. **Decrypt the flag fragments.** `main.12` checks that the argument is a string. It compares the argument with the concatenation `U2..U9`. Then it prints the success fragments `U10`–`U13` or the failure fragments `U14`–`U17`. `K27`–`K30` decode to `DrWe`, `b202`, `4{5CQ`, `7V4}`. `K31`–`K34` decode to `Wron`, `g pa`, `sswo`, `rd`. If you join the success fragments, you get the flag.

9. **Verify the whole chain.** [attachments/scripts/solve.py](attachments/scripts/solve.py) decrypts the asset from the APK and parses the chunk. It checks the asset and bytecode hashes, the proto and instruction counts, every sentinel string and its affine round trip, and the closure upvalue bindings. Then it derives the password and the flag. A summary is recorded in [attachments/evidence/reconstruction.json](attachments/evidence/reconstruction.json).

## Key Findings

- **Flag:** `DrWeb2024{5CQ7V4}`
- **Expected app input:** `O5OIFCBX63BE3VUI4T89PTNN6PFV8MRM`
- **Encryption:** affine cipher `C = (11P + 8) mod 26`; digits `C = (P - 2) mod 10`
- **Decryption:** `P = (19C + 4) mod 26`; digits `P = (C + 2) mod 10`; `0x60` → space
- **Asset format:** XXTEA body + 16-byte key + `0xBB`; decrypted chunk 3,279 bytes, SHA-256 `86a60cb5...979be6`
- **Bytecode:** Lua 5.3.3, 15 protos, 403 instructions, stock opcode order
- **String rule:** short strings (at most 40 bytes) ending in `@` are affine-decoded at load time with the sentinel stripped
- **APK identity:** `s.bespalov.androlua`, label `Crack Me DrWeb2024`, versionName 1.0, versionCode 1, minSdk 28, targetSdk 34
- **Script verification:** `solve.py` checks the flag. It also re-encodes every decoded string, character by character, and checks the round trip.

## Lessons Learned

- A "classic" hint in a reverse-engineering challenge often points to a textbook cipher. If you can recover the parameters from one plaintext/ciphertext pair, the rest of the logic may open up.
- Android apps that run on an embedded scripting engine hide their real checks in Lua assets, not in DEX code. The DEX layer may only show how the script is loaded and called.
- A "custom" bytecode format may just be normal Lua with one changed loader routine. Compare it with the upstream `lundump.c`. Read the opcode-name table from the binary. This is more reliable than guessing the opcode mapping.
- A marker at the end, such as `@`, may be a per-string sentinel that the loader removes, not a separator in the plaintext. Trust the disassembly, not the apparent structure of the decoded text.
- Check every layer with hashes and round trips: the XXTEA length word, the Lua header, full-buffer consumption, affine re-encoding, and closure upvalue bindings.

## Defensive Insights

- Checks and secrets inside an Android app can be recovered by static analysis. If validation or licence logic is sensitive, run it on a server or protect it with a real cryptographic protocol. Do not protect it with a classical cipher inside the app.
- Obfuscating a Lua asset without reproducible tooling does not stop analysis. Strings, call sites, and success messages still show the design.
- When you triage mobile malware or a crackme, combine these steps: list the APK contents, inspect the DEX, review the native libraries, and hash the assets. This gives a complete picture without running the app.
- In production Android apps, disable or monitor dynamic code loading and embedded interpreters. This reduces the attack surface for repackaging and script injection.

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

The original `LeClassique.zip` is published under [source/](source/) (password `drweb`). So are the complete extracted package and the unpacked APK. The package includes `app-release.apk` with `classes.dex`, the native libraries, and the raw `assets/import.lua` asset.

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
- **Editorial note:** This is a standardized English rewrite. The source analysis left the Lua asset encoding unresolved and did not assert XXTEA. This write-up completes that work: it decrypts the asset with XXTEA, parses the custom Lua chunk, and verifies the native sentinel decoder. The original files remain unchanged in the source archive. The binaries and archives are published under `source/` for archival study.
