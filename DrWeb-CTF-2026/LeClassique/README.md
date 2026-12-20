# LeClassique

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering — Android/Lua crackme and classical cipher (analytical) |
| Difficulty | Not Specified |

> **Provenance note.** The source package dates the challenge to the Dr.Web CTF 2026 (1405) event window. The `DrWeb2024{...}` wrapper is the challenge flag format and is not evidence of the event year. Category and difficulty are analytical. See the [repository README](../../README.md).

## Challenge Description

The challenge begins with `LeClassique.zip`, a WinZip AES-256 archive protected with the password `drweb`. Decrypting it yields `app-release.apk`, an Android application labelled **"Crack Me DrWeb2024"**. The source analysis records the hint that "everything here is classic", pointing toward a classical cipher rather than modern cryptography.

The objective is to determine the password expected by the app and recover the flag from the encrypted success-message fragments. The flag format is `DrWeb2024{...}`. The APK and Lua binaries were analysed statically; the Android app was not installed or executed.

## Technical Background

- **WinZip AES.** The outer ZIP uses compression method 99 (WinZip AES), AE-2 authentication, AES-256, and DEFLATE as the underlying compression method.
- **Android package and DEX.** The APK contains the Lua-based AndroLua runtime (`s.bespalov.androlua`) and a large `classes.dex`. Java code invokes a Lua script through `require('import')` and `ctf.check(...)`, with a custom Lua loader that resolves `assets/import.lua`.
- **Lua 5.3.3 via `libluajava.so`.** The APK ships native Lua libraries for `armeabi-v7a` and `x86`. The encrypted/obfuscated script asset is loaded into Lua and executes the input check.
- **Affine cipher.** The check logic uses an affine transformation over the 26-letter alphabet, `C = (11P + 8) mod 26`, and an independent digit rotation `C = (P - 2) mod 10`.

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

4. **Handle the script asset conservatively.** `assets/import.lua` is not plaintext Lua and is not standard Lua bytecode. The source analysis originally considered XXTEA, but that hypothesis could not be reproduced and is therefore **not** asserted here. The raw asset is preserved in the published source package as `source/extracted/LeClassique_CTF_Writeup/LeClassique_Writeup/evidence/import.lua.bin` and inside `source/unpacked/LeClassique_zip/app-release.apk`; the flag logic is recovered from the strings and validation relations documented in the source report.

5. **Recover the affine parameters.** The Lua logic validates known strings by encrypting them and comparing against embedded ciphertext. The mapping `string` → `yjnsvw` gives the affine parameters:

   ```text
   Encryption: C = (11P + 8) mod 26
   Decryption: P = (19C + 4) mod 26
   ```

   Digits are transformed separately:

   ```text
   Encryption: C = (P - 2) mod 10
   Decryption: P = (C + 2) mod 10
   ```

   The source evidence lists additional validation pairs: `userdata` → `uyanpiji`, `java.lang` → `difi.zivw`, and `cannot find` → `eivvgj lsvp`. The inverse function is implemented and round-trip checked in [attachments/scripts/affine_decode.py](attachments/scripts/affine_decode.py).

6. **Recover the expected input.** The encrypted password literal found in the script is:

   ```text
   G3GS@LETB@41TA@1FUS@2J67@RJVV@4RLF@6KNK@
   ```

   Applying the affine inverse and the digit shift character by character yields:

   ```text
   O5OI@FCBX@63BE@3VUI@4T89@PTNN@6PFV@8MRM@
   ```

   The `@` characters are group separators and are not part of the input. The expected input is therefore:

   ```text
   O5OIFCBX63BE3VUI4T89PTNN6PFV8MRM
   ```

7. **Decrypt the flag fragments.** The success output is assembled from four encrypted fragments. Decoding each fragment with the same inverse transform gives:

   | Ciphertext fragment | Decoded text (with separator) |
   | --- | --- |
   | `PnQa@` | `DrWe@` |
   | `t080@` | `b202@` |
   | `2{3EC@` | `4{5CQ@` |
   | `5F2}@` | `7V4}@` |

   Removing the `@` separators and concatenating yields:

   ```text
   DrWeb2024{5CQ7V4}
   ```

## Key Findings

- **Flag:** `DrWeb2024{5CQ7V4}`
- **Expected app input:** `O5OIFCBX63BE3VUI4T89PTNN6PFV8MRM`
- **Encryption:** affine cipher `C = (11P + 8) mod 26`; digits `C = (P - 2) mod 10`
- **Decryption:** `P = (19C + 4) mod 26`; digits `P = (C + 2) mod 10`
- **APK identity:** `s.bespalov.androlua`, label `Crack Me DrWeb2024`, versionName 1.0, versionCode 1, minSdk 28, targetSdk 34
- **Asset caveat:** `assets/import.lua` is not plaintext Lua or standard bytecode. The original XXTEA assumption could not be reproduced and is not claimed. The raw asset is published as `source/extracted/LeClassique_CTF_Writeup/LeClassique_Writeup/evidence/import.lua.bin` and inside the APK under `source/`.
- **Script verification:** `affine_decode.py` asserts the flag and performs per-character round-trip re-encryption against every ciphertext fragment.

## Lessons Learned

- "Classic" hints in reverse-engineering challenges often point to textbook ciphers; recovering the parameters from a single plaintext/ciphertext pair can unlock the rest of the logic.
- Android apps built on embedded scripting runtimes hide their real checks in Lua assets rather than DEX code. The DEX layer may only show how the script is loaded and invoked.
- Unknown asset encodings should be reported as unresolved when a proposed format cannot be reproduced. Speculation about XXTEA is not evidence.
- A separators-only character such as `@` may be preserved by a cipher that only transforms letters and digits. Stripping separators before using a password is essential.
- Round-trip assertions catch transcription errors in affine parameters and digit-shift directions.

## Defensive Insights

- Client-side Android checks and secrets can be recovered through static analysis. Sensitive validation or licence logic should run on a server or be protected by a proper cryptographic protocol, not by a classical cipher embedded in an app.
- Obfuscating a Lua asset without reproducible tooling does not prevent analysis; strings, call sites, and success messages still expose the design.
- For mobile malware or crackme triage, combining APK inventory, DEX inspection, native library review, and asset hashing gives a complete picture without executing the app.
- Disabling or monitoring dynamic code loading and embedded interpreters in production Android apps reduces the attack surface for repackaging and script injection.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [attachments/scripts/affine_decode.py](attachments/scripts/affine_decode.py) | Affine/digit decoder and round-trip verifier for the password and flag |
| [attachments/scripts/extract_outer_zip.py](attachments/scripts/extract_outer_zip.py) | WinZip AES extractor for `LeClassique.zip` |
| [attachments/scripts/apk_inventory.py](attachments/scripts/apk_inventory.py) | APK inventory and metadata extraction |
| [attachments/scripts/dex_inspect.py](attachments/scripts/dex_inspect.py) | DEX inspection helper |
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
- [Wikipedia — Affine cipher](https://en.wikipedia.org/wiki/Affine_cipher)

## Original Source

- **Original package:** `LeClassique_CTF_Writeup/LeClassique_Writeup/` (source archive `LeClassique_CTF_Writeup.zip`).
- **Original language:** Persian.
- **Materials used:** `LeClassique_Writeup.md`, scripts, evidence files, and `requirements.txt`.
- **Editorial note:** This is a standardized English rewrite. The unresolved Lua-asset encoding and the non-claim of XXTEA are preserved from the source analysis. The original files remain unchanged in the source archive; binaries and archives are published under `source/` for archival study.
