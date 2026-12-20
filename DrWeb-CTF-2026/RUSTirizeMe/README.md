# RUSTirizeMe

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering — Rust PE and malware-style static analysis (analytical) |
| Difficulty | Not Specified |

> **Provenance note.** The source package puts this challenge in the Dr.Web CTF 2026 (1405) event window. The `DrWeb{...}` wrapper is only the flag format. It is not proof of the event year. The category and difficulty come from analysis. See the [event README](../README.md).

## Challenge Description

The original write-up gives these challenge details:

- Archive: `RUSTirizeMe.rar` (password `drweb`)
- Extracted executable: `not_a_stealer.exe`
- Text hint: "re-written resources and new naming with `DrWebX`"

The hint says clearly that `DrWebX` is a text clue. Do **not** add it to the flag. The accepted flag comes only from the program's logic:

```text
DrWeb{T1nyFl6}
```

We treat the executable as a suspicious sample that looks like a stealer (a program that steals data). We analysed it **statically only** (we read it and did not run it). The original source package had only a placeholder README in its `input/` directory. The sample itself is inside the password-protected `RUSTirizeMe.rar`. It is also published unpacked at `source/unpacked/RUSTirizeMe_rar/not_a_stealer.exe`. Do not run it.

## Technical Background

- **Rust PE32+ executable.** The sample is a 64-bit Windows program (PE file) built from Rust. Static metadata, imports, strings, and disassembly of `.rdata`/`.text` are enough to find the check logic.
- **MD5 table in `.rdata`.** One block starts with `APPDATA`. It holds 14 MD5 hashes in a row. Each hash has 32 characters and sits at a fixed step (stride). Each hash is the MD5 of one printable ASCII character. There are only a few printable characters, so we can hash each one and look for a match.
- **A permutation from the `LEA` order.** The order of the hashes in the file is not the flag order. `LEA` instructions in `.text` point to the 14 entries in a different order. That order is a permutation (a new arrangement) of the indices.
- **A decoy Base64 constant.** There is a second Base64 string. It decodes to a `DrWebCTF2024...` string that the program does not use. It is not the accepted flag.
- **Signs of a stealer.** Some strings point to Telegram Desktop data, a geolocation API, a local C2 endpoint (a server that controls malware), a ZIP format for sending data out, and a machine GUID. These are only signs in the file. We did not create any network or host activity.

## Analysis Overview

1. **Look at the PE file without running it.** The source analysis lists the sample SHA-256 as `d73a95a6836ef2530eea751f0beababdbd05bce5ae9fa8711e4a26b55b4c3632` and the PE timestamp as `2024-10-24 12:49:23 UTC`. We never ran the file. We pulled out the PE headers, sections, imports, and printable strings with the scripts in `attachments/scripts/`.

2. **Find the `APPDATA` MD5 block.** In `.rdata`, at file offset `0x181308` (VA `0x140182D08`), there is a blob that starts with `APPDATA`. It holds 14 MD5 hashes. Each hash has 32 hex characters, and they are `0x20` bytes apart (stride). The first hash starts at VA `0x140182D0F`. The hashes and constants are saved in [attachments/evidence/md5_hashes.txt](attachments/evidence/md5_hashes.txt).

3. **Reverse each MD5 hash.** For each of the 14 hashes, we computed `MD5(c)` for every printable ASCII character `c` (`0x20..0x7e`). Each hash matches exactly one character. In the order stored in the file, the characters are:

   ```text
   WFDreb{T1nyl6}
   ```

4. **Apply the `LEA` permutation.** The disassembly of `.text` shows the program loading the 14 string pointers (made from the hashes) in this index order:

   ```python
   [2, 3, 0, 4, 5, 6, 7, 8, 9, 10, 1, 11, 12, 13]
   ```

   When we reorder the stored characters by this index vector, we get:

   ```text
   DrWeb{T1nyFl6}
   ```

   The evidence is in [attachments/evidence/flag_recovery.txt](attachments/evidence/flag_recovery.txt) and [attachments/evidence/disassembly_flag.txt](attachments/evidence/disassembly_flag.txt); the code is [attachments/scripts/recover_flag.py](attachments/scripts/recover_flag.py).

5. **Set the decoy constant aside.** There is a second Base64 string:

   ```text
   RHJXZWJDVEYyMDI0a2tra2trZWVlZWVlZXl5eXl5eQ==
   ```

   It decodes to `DrWebCTF2024kkkkkkeeeeeeeyyyyyy`. The program does not use it on the flag path. The source warning about `DrWebX` also says the clue text is not part of the flag. See [attachments/evidence/decoded_constants.txt](attachments/evidence/decoded_constants.txt).

6. **Check the stealer-style signs (without running the file).** Static strings and disassembly show signs of behaviour:

   | Indicator | Value |
   | --- | --- |
   | Local data path | `%APPDATA%\Telegram Desktop\tdata` |
   | Geolocation URL | `http://ip-api.com/json/?fields=country,countryCode,query` |
   | Local endpoint | `http://localhost:777/badguysserver` |
   | Custom header | `X-STEAL` |
   | Archive format | `application/zip` |
   | Machine identifier registry path | `SOFTWARE\Microsoft\Cryptography\MachineGuid` |

   We note these only for analysis and defense. We did not run a live sample and did not try any outbound connection. The focused and UTF-16LE string dumps are in [attachments/evidence/strings_focus.txt](attachments/evidence/strings_focus.txt) and [attachments/evidence/strings_utf16le.txt](attachments/evidence/strings_utf16le.txt); the disassembly around the indicators is in [attachments/evidence/disassembly_iocs.txt](attachments/evidence/disassembly_iocs.txt).

## Key Findings

- **Flag:** `DrWeb{T1nyFl6}`
- **Stored-order character string:** `WFDreb{T1nyl6}`
- **Reordering vector:** `[2, 3, 0, 4, 5, 6, 7, 8, 9, 10, 1, 11, 12, 13]`
- **Encoding:** each character is stored as its MD5 hash in `.rdata` at file offset `0x181308` (VA `0x140182D08`), 14 entries with stride `0x20`
- **Decoy:** `RHJXZWJDVEYyMDI0a2tra2trZWVlZWVlZXl5eXl5eQ==` → `DrWebCTF2024kkkkkkeeeeeeeyyyyyy` (unused)
- **Sample SHA-256:** `d73a95a6836ef2530eea751f0beababdbd05bce5ae9fa8711e4a26b55b4c3632`
- **Scope:** static analysis only. The source package's `input/` folder has only a placeholder. The sample is at `source/unpacked/RUSTirizeMe_rar/not_a_stealer.exe` (and inside the original `RUSTirizeMe.rar`).

## Lessons Learned

- A small search space breaks weak hash-based hiding. The MD5 of one printable character is easy to reverse: just try all of them.
- The order of data in a binary is not always the logical order. We compared `.rdata` with the `LEA` instructions in `.text` and found the permutation that gives the real flag.
- Always check a flag-looking decoy against the real control flow before you accept it. The `DrWebX` hint warns you not to force clue text into the answer.
- Static analysis of a stealer-like sample is enough to find indicators and the challenge answer. We do not risk our computer.
- Build files and placeholder files like `input/README.txt` are useful clues about where things came from. They show what was left out of the input folder on purpose and stop false ideas about what can be rebuilt.

## Defensive Insights

The static indicators look like common infostealer methods:

- Reading `%APPDATA%\Telegram Desktop\tdata` targets Telegram session data.
- Asking `ip-api.com` finds the location of the victim or host.
- Sending ZIP data to `http://localhost:777/badguysserver` with a custom `X-STEAL` header looks like a local endpoint for sending data out or for testing.
- Reading `MachineGuid` gives a stable ID for the machine.

Defenders should treat these strings as suspicious in unsigned Rust binaries. This is even more true when the program also creates archives and makes outbound HTTP requests. Good controls are: limit access to messenger data folders, watch for unexpected access to browser/Telegram storage, block outbound requests that are not approved, and alert when a program imports archive or network functions with no clear business need. We did not run a live sample. These are static observations, not confirmed runtime actions.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [attachments/scripts/analyze_pe.py](attachments/scripts/analyze_pe.py) | Static PE header/section/import inspection |
| [attachments/scripts/extract_strings.py](attachments/scripts/extract_strings.py) | Printable and UTF-16LE string extraction |
| [attachments/scripts/recover_flag.py](attachments/scripts/recover_flag.py) | MD5-table inversion and permutation recovery |
| [attachments/scripts/verify_hashes.py](attachments/scripts/verify_hashes.py) | Verifies the input sample against recorded hashes |
| [attachments/run_all.sh](attachments/run_all.sh) | End-to-end script wrapper |
| [attachments/requirements.txt](attachments/requirements.txt) | Python requirements (if any) |
| [attachments/evidence/flag_recovery.txt](attachments/evidence/flag_recovery.txt) | Step-by-step flag recovery output |
| [attachments/evidence/md5_hashes.txt](attachments/evidence/md5_hashes.txt) | 14 extracted MD5 entries |
| [attachments/evidence/decoded_constants.txt](attachments/evidence/decoded_constants.txt) | Base64 constant analysis and unused decoy |
| [attachments/evidence/pe_analysis.txt](attachments/evidence/pe_analysis.txt) | PE header/section summary |
| [attachments/evidence/file_manifest.txt](attachments/evidence/file_manifest.txt) | Layout and offsets of relevant PE regions |
| [attachments/evidence/sample_metadata.txt](attachments/evidence/sample_metadata.txt) | Sample size, hashes, and timestamps |
| [attachments/evidence/imports.txt](attachments/evidence/imports.txt) | Imported functions |
| [attachments/evidence/disassembly_flag.txt](attachments/evidence/disassembly_flag.txt) | Disassembly of the flag-ordering code |
| [attachments/evidence/disassembly_iocs.txt](attachments/evidence/disassembly_iocs.txt) | Disassembly around stealer-style indicators |
| [attachments/evidence/strings_focus.txt](attachments/evidence/strings_focus.txt) | Focused indicator strings |
| [attachments/evidence/strings_utf16le.txt](attachments/evidence/strings_utf16le.txt) | UTF-16LE strings |
| [attachments/evidence/verify_hashes.txt](attachments/evidence/verify_hashes.txt) | Hash verification log |
| [attachments/evidence/](attachments/evidence/) | Directory containing all evidence text files |
| [source/](source/) | Original package, full extracted source tree, and recursively unpacked nested archives; file inventory in [source-manifest.tsv](../source-manifest.tsv) |
| [assets/.gitkeep](assets/.gitkeep) | Placeholder; the challenge supplied no image assets |

The 591 KB `strings_ascii.txt` dump, the sample binary, and the original `RUSTirizeMe.rar` are in [source/](source/). The sample was missing from the source package's `input/` directory. But it is inside `RUSTirizeMe.rar` and at `source/unpacked/RUSTirizeMe_rar/not_a_stealer.exe`. [attachments/evidence/file_manifest.txt](attachments/evidence/file_manifest.txt) records its hashes and offsets.

## References

- [RFC 1321 — The MD5 Message-Digest Algorithm](https://www.rfc-editor.org/rfc/rfc1321)
- [Microsoft Learn — PE Format](https://learn.microsoft.com/en-us/windows/win32/debug/pe-format)
- [Rust programming language](https://www.rust-lang.org/)

## Original Source

- **Original package:** `RUSTirizeMe-Complete-Writeup/RUSTirizeMe-Complete-Writeup/` (source archive `RUSTirizeMe-Complete-Writeup.zip`).
- **Original language:** Persian.
- **Materials used:** the source package's `writeup.md` and `README.md`, scripts, `run_all.sh`, `requirements.txt`, and evidence text files.
- **Editorial note:** This is a standard English rewrite. The source package's `input/` folder left out the executable on purpose. But the executable is inside its `RUSTirizeMe.rar`, which is in `source/` together with the unpacked sample. The originals are unchanged.
