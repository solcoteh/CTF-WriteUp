# WeNeedYOU

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering — Android APK, JNI and SQLite recovery (analytical) |
| Difficulty | Not Specified |

> **Provenance note.** The source package dates the challenge to the Dr.Web CTF 2026 (1405) event window. The `DrWeb2024{...}` wrapper is the challenge flag format and is not evidence of the event year. Category and difficulty are analytical. See the [repository README](../../README.md).

## Challenge Description

The handout is `WeNeedYOU.zip`, a WinZip AES-256 archive protected with the password `drweb`. It contains one Android application, `quiz.apk`:

| Field | Value |
| --- | --- |
| APK size | 12,070,297 bytes |
| APK SHA-256 | `003a8b0924bd5c5277588206d70d8e1e82329dabde14595b6d065af21e467032` |
| Package | `com.example.myapplication` |
| Architecture analysed | `arm64-v8a` native libraries (APK also ships `armeabi-v7a`, `x86`, and `x86_64`) |

The source package does not preserve a formal prose prompt. The APK contains a chain of broadcast receivers backed by JNI libraries. The chain reconstructs an encrypted SQLite database asset, `wtf1.db`, into `outBd.db`. A hidden Russian hint embedded in DEX bytecode explains how to read the flag from four columns of that database. The flag format is `DrWeb2024{...}`.

All work was static. The APK was neither installed nor executed.

## Technical Background

- **WinZip AES archive.** The outer ZIP uses compression method 99, AES-256 (strength 3), AE-2 authentication, PBKDF2-HMAC-SHA1 with 1,000 iterations, a 16-byte salt, a 2-byte password verifier, a 10-byte HMAC-SHA1 authentication code, and a 32-bit little-endian counter starting at 1. The encrypted payload uses CTR mode, followed by raw DEFLATE.
- **Android receiver chain.** DEX code and native libraries form a three-stage broadcast pipeline using the actions `PrybilGodzhiSatoru`, `AltushkiSgosUslug`, and `DialogiTarantino`.
- **Hidden hint in DEX bytecode.** `UnusedActivity.setStringText()` avoids the normal string table and builds a 799-byte UTF-8 Russian string via a `fill-array-data` payload in `classes2.dex`.
- **JNI database transform.** `MyReceiver3.StartKek([B)[B` in `liblastLib.so` reads `assets/wtf1.db`, XORs it with a 64-byte repeating key (`index & 0x3f`), and inserts zero-filled runs to reconstruct a valid seven-page SQLite database.
- **Known-plaintext key recovery.** Because the first 64 bytes of a SQLite 3 file are a well-defined file header, the 64-byte XOR key can be recovered directly as `ciphertext XOR known_header` without first reproducing the intermediate broadcast values.
- **SQLite database.** The recovered `outBd.db` is 28,672 bytes (7 × 4,096-byte pages), passes `PRAGMA integrity_check`, and contains `random_table(idCol INTEGER PRIMARY KEY AUTOINCREMENT, column1 TEXT, column2 TEXT, column3 TEXT, column4 TEXT)` with 256 rows.

## Analysis Overview

1. **Extract `quiz.apk`.** Decrypt `WeNeedYOU.zip` with the password `drweb` using [attachments/scripts/extract_winzip_aes.py](attachments/scripts/extract_winzip_aes.py) to obtain `quiz.apk`. The script verifies the password verifier and HMAC before decompressing. The extraction is limited to this single-entry archive layout.

2. **Inventory the APK and receiver chain.** The APK contains two DEX files, resources/assets, and seven native libraries:

   | Library | Role |
   | --- | --- |
   | `libsandwitchLib.so` | `MyReceiver.vseyKuchke([B)`; broadcasts action `AltushkiSgosUslug` |
   | `libTobi_King_tsigan.so` | `MyReceiver2.smackThat_aLoliMou([B)`; broadcasts action `DialogiTarantino` |
   | `liblastLib.so` | `MyReceiver3.StartKek([B)[B`; reads `assets/wtf1.db` and produces `outBd.db` bytes |
   | `libKakyatoNeLaitovaia.so` | Helper JNI/name-decoding routines for receivers |
   | `liblaitovayaLiba.so` | Quiz-related JNI routines |
   | `liblaitovaya_esho.so` | Helpers for an obfuscated class |
   | `libkekovaya.so` | Helpers for class `Helper` |

   The chain, verified from DEX and `.rodata` strings, is:

   ```text
   PrybilGodzhiSatoru
       -> MyReceiver.onReceive() / vseyKuchke (libsandwitchLib.so)
       -> broadcast AltushkiSgosUslug
       -> MyReceiver2.onReceive() / smackThat_aLoliMou (libTobi_King_tsigan.so)
       -> broadcast DialogiTarantino
       -> MyReceiver3.onReceive(): reflectively resolves StartKek([B)[B
       -> liblastLib.so reads assets/wtf1.db
       -> Java writes getFilesDir()/outBd.db
   ```

   Supporting notes are in [attachments/analysis/receiver_chain.md](attachments/analysis/receiver_chain.md), [attachments/analysis/dex_notes.md](attachments/analysis/dex_notes.md), and [attachments/analysis/jni_exports_arm64.md](attachments/analysis/jni_exports_arm64.md).

3. **Extract the hidden Russian hint.** In `classes2.dex`, `UnusedActivity.setStringText()` has its code item at offset `0x187ebc` with a `fill-array-data` payload (`element_width = 1`, `element_count = 799`). [attachments/scripts/extract_hidden_hint.py](attachments/scripts/extract_hidden_hint.py) locates and decodes the payload to `hidden_hint_ru.txt`. The hint says, in translation:

   > Find the database `outBd.db` in the app's files directory (`data/data/.../files/`). The flag is concatenated from four column values of a table. Take row 90 from the first column (`column1`). The trailing digit of the first flag part is the row number in the next column. For each subsequent row number, take the decimal ASCII value of the last character of the preceding part (for example, `z` = 122 selects row 122 in the next column).

   The original text and translation are preserved in [attachments/analysis/hidden_hint_ru.txt](attachments/analysis/hidden_hint_ru.txt) and [attachments/analysis/hidden_hint_fa.md](attachments/analysis/hidden_hint_fa.md).

4. **Reverse the native database transform.** `Java_com_example_myapplication_MyReceiver3_StartKek` in `liblastLib.so` (at `0x1f2a0`) opens `assets/wtf1.db` through `AAssetManager_open` and calls a transform helper at `0x1eef0`. The helper:

   - XORs each byte with `key[i & 0x3f]`, giving a 64-byte repeating key schedule.
   - Inserts zero-filled regions to convert the 20,912-byte asset into a 28,672-byte file:

     ```python
     out = xored[:0x70] + b"\x00" * 0xE80 + xored[0x70:0x1190] + b"\x00" * 0xFD0 + xored[0x1190:]
     ```

   The disassembly is in [attachments/analysis/liblastLib_StartKek.asm](attachments/analysis/liblastLib_StartKek.asm) and [attachments/analysis/liblastLib_transform_helper.asm](attachments/analysis/liblastLib_transform_helper.asm).

5. **Recover the effective 64-byte key by known plaintext.** The first 64 bytes of a SQLite database are known from the file format and the observed database header:

   ```text
   53514c69746520666f726d6174203300100001010040202000000006000000070000000000000000000000010000000400000000000000000000000100000000
   ```

   XORing these with the first 64 bytes of `wtf1.db` yields the effective key:

   ```text
   daa45969ab30b942d9a45930b930b90a6973bf30b950f93dabe4d950f9107978a933bf50f9d0f978a9e4d9d0f9d0f95befe4d9d0f970b929abf3bf70b970b970
   ```

   The derivation is documented in [attachments/analysis/known_plaintext.md](attachments/analysis/known_plaintext.md) and implemented in [attachments/scripts/rebuild_outbd.py](attachments/scripts/rebuild_outbd.py). The resulting `outBd.db` has SHA-256 `4ce7421b...`, passes `PRAGMA integrity_check`, and contains 256 rows in `random_table`.

6. **Walk the row chain.** Following the hint across the four columns:

   | Step | Column | Row | Value | Next row from |
   | ---: | --- | ---: | --- | --- |
   | 1 | `column1` | 90 | `DrWeb2024` | trailing digits `24` |
   | 2 | `column2` | 24 | `{oJ8skYby` | last character `y` → ASCII 121 |
   | 3 | `column3` | 121 | `MfE7k8TpfTYg17B` | last character `B` → ASCII 66 |
   | 4 | `column4` | 66 | `cfeBNdABViTeDPGDN2vs}` | end |

   Concatenating the four values with no separator gives the flag. The solver is [attachments/scripts/solve_flag.py](attachments/scripts/solve_flag.py); its recorded output is [attachments/output/solve.log](attachments/output/solve.log). The source package notes that an earlier wrong path (`4 → 87 → 107`) produced a malformed result, confirming the row rule.

## Key Findings

- **Flag:** `DrWeb2024{oJ8skYbyMfE7k8TpfTYg17BcfeBNdABViTeDPGDN2vs}`
- **Row chain:** `column1[90] = DrWeb2024` → `column2[24] = {oJ8skYby` → `column3[121] = MfE7k8TpfTYg17B` → `column4[66] = cfeBNdABViTeDPGDN2vs}`
- **Effective 64-byte XOR key:** `daa45969ab30b942d9a45930b930b90a6973bf30b950f93dabe4d950f9107978a933bf50f9d0f978a9e4d9d0f9d0f95befe4d9d0f970b929abf3bf70b970b970`
- **Database padding:** zero runs of `0xE80` and `0xFD0` bytes inserted after XOR
- **Database:** `outBd.db`, 28,672 bytes (7 pages of 4,096), `PRAGMA integrity_check` OK, `random_table` with 256 records
- **Hidden hint:** 799-byte `fill-array-data` payload at `classes2.dex` code item offset `0x187ebc`
- **APK size / SHA-256:** 12,070,297 bytes / `003a8b0924bd5c5277588206d70d8e1e82329dabde14595b6d065af21e467032`

## Lessons Learned

- Native Android libraries can carry the real transform while Java only orchestrates broadcasts. Mapping the receiver graph and JNI exports gives the full dataflow before deeper disassembly.
- Hard-coded repeating-key XOR is trivially broken with known plaintext. SQLite's fixed 100-byte header structure is more than enough to recover a 64-byte key.
- Hidden data can live outside the string table. `fill-array-data` payloads in DEX are easy to overlook if analysis only searches readable strings.
- Format-aware reconstruction is verifiable: SQLite's page size, integrity check, schema, and row count confirm that the decrypted bytes form the intended database.
- The intermediate broadcast payloads did not need to be simulated end-to-end; understanding the final transformation and its output format was sufficient. Still, recording the full chain explains how the app was designed to produce the database.

## Defensive Insights

- Do not protect confidential data with repeating-key XOR or other custom obfuscation in mobile assets. Keys and outputs are recoverable statically.
- Mobile apps should not embed secrets, licence data, or answers in assets or native libraries. Use server-side verification and short-lived tokens instead.
- Obfuscating method names and using reflection raises analysis cost only marginally; DEX inspection and JNI export/string analysis quickly reveal the chain.
- For defenders, an app with multiple dynamically registered receivers passing byte arrays between JNI libraries is unusual and warrants review. Broadcast-based internal IPC can be hijacked by other components unless protected by permissions or made non-exported.
- Store sensitive local files with platform-backed encryption (e.g. Android Keystore) rather than app-private directories containing merely transformed plaintext.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [attachments/run_all.sh](attachments/run_all.sh) | End-to-end reproduction wrapper |
| [attachments/scripts/extract_winzip_aes.py](attachments/scripts/extract_winzip_aes.py) | WinZip AES-256 extractor for `WeNeedYOU.zip` |
| [attachments/scripts/extract_hidden_hint.py](attachments/scripts/extract_hidden_hint.py) | Extracts the 799-byte `fill-array-data` hint from `classes2.dex` |
| [attachments/scripts/rebuild_outbd.py](attachments/scripts/rebuild_outbd.py) | Recovers the 64-byte key and rebuilds `outBd.db` |
| [attachments/scripts/solve_flag.py](attachments/scripts/solve_flag.py) | Rebuilds the database and follows the four-column row chain |
| [attachments/analysis/receiver_chain.md](attachments/analysis/receiver_chain.md) | Receiver and native-library chain summary |
| [attachments/analysis/dex_notes.md](attachments/analysis/dex_notes.md) | DEX call-site notes |
| [attachments/analysis/jni_exports_arm64.md](attachments/analysis/jni_exports_arm64.md) | JNI export inventory |
| [attachments/analysis/known_plaintext.md](attachments/analysis/known_plaintext.md) | SQLite header, XOR key recovery |
| [attachments/analysis/liblastLib_StartKek.asm](attachments/analysis/liblastLib_StartKek.asm) | Disassembly of `StartKek` |
| [attachments/analysis/liblastLib_transform_helper.asm](attachments/analysis/liblastLib_transform_helper.asm) | Disassembly of the XOR/padding helper |
| [attachments/analysis/hidden_hint_ru.txt](attachments/analysis/hidden_hint_ru.txt) | Extracted original Russian hint |
| [attachments/analysis/hidden_hint_fa.md](attachments/analysis/hidden_hint_fa.md) | Source-package Persian translation/notes on the hint |
| [attachments/output/solve.log](attachments/output/solve.log) | Recorded solver output |
| [attachments/requirements.txt](attachments/requirements.txt) | Python requirements |
| [attachments/SHA256SUMS.txt](attachments/SHA256SUMS.txt) | SHA-256 hashes from the source package |
| [source/](source/) | Original package, full extracted source tree, and recursively unpacked nested archives; file inventory in [source-manifest.tsv](../source-manifest.tsv) |
| [assets/.gitkeep](assets/.gitkeep) | Placeholder; the challenge supplied no image assets |

The original `WeNeedYOU.zip`, the complete extracted package (including `quiz.apk` with its DEX files and native libraries, raw encrypted `wtf1.db`, recovered `outBd.db`, and key binary files), and the unpacked APK are published under [source/](source/) (password `drweb`). Scripts, text evidence, and logs are also included.

## References

- [PKWARE — APPNOTE.TXT (WinZip AES)](https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT)
- [SQLite — Database file format](https://www.sqlite.org/fileformat.html)
- [Android Developers — DEX file format](https://source.android.com/docs/core/runtime/dex-format)
- [Android Developers — Java Native Interface (JNI)](https://developer.android.com/training/articles/perf-jni)
- [RFC 2898 — PKCS #5: Password-Based Cryptography Specification (PBKDF2)](https://www.rfc-editor.org/rfc/rfc2898)

## Original Source

- **Original package:** `DrWeb-Writeup_WeNeedYOU/DrWeb-Writeup/` (source archive `DrWeb-Writeup_WeNeedYOU.zip`).
- **Original language:** Persian (with the extracted Russian hint preserved).
- **Materials used:** `README.md`, `scripts/` (4 scripts), `analysis/` (8 files), `output/solve.log`, `requirements.txt`, and `SHA256SUMS.txt`.
- **Editorial note:** This is a standardized English rewrite. Scripts, disassembly, and logs were copied unchanged. Originals remain in the untouched source archive and are published under `source/`, including the APK, raw and rebuilt databases, and original encrypted archive.
