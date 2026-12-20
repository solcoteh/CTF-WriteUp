# RUSTirizeMe

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering — Rust PE and malware-style static analysis (analytical) |
| Difficulty | Not Specified |

> **Provenance note.** The source package dates the challenge to the Dr.Web CTF 2026 (1405) event window. The `DrWeb{...}` wrapper is the challenge flag format and is not evidence of the event year. Category and difficulty are analytical. See the [repository README](../../README.md).

## Challenge Description

The source write-up records the following challenge details:

- Archive: `RUSTirizeMe.rar` (password `drweb`)
- Extracted executable: `not_a_stealer.exe`
- Text hint: "re-written resources and new naming with `DrWebX`"

The hint explicitly says `DrWebX` is a textual clue and should **not** be appended to the flag. The accepted flag is recovered strictly from the binary's logic:

```text
DrWeb{T1nyFl6}
```

The executable is treated as a suspicious stealer-like sample and was analysed **statically only**. The original source package shipped only a placeholder README in its `input/` directory; the sample itself is inside the password-protected `RUSTirizeMe.rar` and is published in unpacked form at `source/unpacked/RUSTirizeMe_rar/not_a_stealer.exe`. Do not execute it.

## Technical Background

- **Rust PE32+ executable.** The sample is a 64-bit Windows PE compiled from Rust. Static metadata, imports, strings, and `.rdata`/`.text` disassembly are sufficient to recover the validation logic.
- **MD5 table in `.rdata`.** A block beginning with `APPDATA` contains 14 consecutive 32-character MD5 digests at a fixed stride. Each digest equals the MD5 of one printable ASCII character, so each can be inverted by hashing the small printable-character space.
- **Permutation via `LEA` order.** The order of hashes in the file is not the final flag order. `LEA` instructions in `.text` reference the 14 entries in a different order, defining a permutation of indices.
- **Decoy Base64 constant.** A separate Base64 string decodes to an unused `DrWebCTF2024...` string. It is not the accepted flag.
- **Stealer-style indicators.** Strings reference Telegram Desktop data, a geolocation API, a local C2 endpoint, a ZIP exfiltration format, and a machine GUID. These are static indicators only; no network or host activity was generated.

## Analysis Overview

1. **Inspect the PE statically.** The source analysis records the sample SHA-256 as `d73a95a6836ef2530eea751f0beababdbd05bce5ae9fa8711e4a26b55b4c3632` and PE timestamp `2024-10-24 12:49:23 UTC`. The file was never executed. PE headers, sections, imports, and printable strings were extracted with the scripts in `attachments/scripts/`.

2. **Locate the `APPDATA` MD5 block.** At file offset `0x181308` (VA `0x140182D08`), `.rdata` contains an `APPDATA`-prefixed blob with 14 MD5 hashes, each 32 hex characters, at stride `0x20`; the first hash starts at VA `0x140182D0F`. The hashes and extracted constants are preserved in [attachments/evidence/md5_hashes.txt](attachments/evidence/md5_hashes.txt).

3. **Invert each MD5 hash.** For each of the 14 digests, compute `MD5(c)` for every printable ASCII character `c` (`0x20..0x7e`). Each hash matches exactly one character. In stored file order, the characters are:

   ```text
   WFDreb{T1nyl6}
   ```

4. **Apply the `LEA` permutation.** Disassembly of `.text` shows the program loading the 14 hash-derived string pointers in this index order:

   ```python
   [2, 3, 0, 4, 5, 6, 7, 8, 9, 10, 1, 11, 12, 13]
   ```

   Reordering the stored characters by that index vector gives:

   ```text
   DrWeb{T1nyFl6}
   ```

   The evidence is in [attachments/evidence/flag_recovery.txt](attachments/evidence/flag_recovery.txt) and [attachments/evidence/disassembly_flag.txt](attachments/evidence/disassembly_flag.txt); the implementation is [attachments/scripts/recover_flag.py](attachments/scripts/recover_flag.py).

5. **Dismiss the decoy constant.** A second Base64 string is present:

   ```text
   RHJXZWJDVEYyMDI0a2tra2trZWVlZWVlZXl5eXl5eQ==
   ```

   It decodes to `DrWebCTF2024kkkkkkeeeeeeeyyyyyy`. The binary does not use it in the flag path, and the source warning about `DrWebX` confirms that the clue text is not part of the flag. See [attachments/evidence/decoded_constants.txt](attachments/evidence/decoded_constants.txt).

6. **Check the stealer-style indicators (without executing).** Static strings and disassembly expose behaviour-like indicators:

   | Indicator | Value |
   | --- | --- |
   | Local data path | `%APPDATA%\Telegram Desktop\tdata` |
   | Geolocation URL | `http://ip-api.com/json/?fields=country,countryCode,query` |
   | Local endpoint | `http://localhost:777/badguysserver` |
   | Custom header | `X-STEAL` |
   | Archive format | `application/zip` |
   | Machine identifier registry path | `SOFTWARE\Microsoft\Cryptography\MachineGuid` |

   These are recorded for analysis and defensive awareness only. No live sample was executed and no outbound connection was attempted. Focused and UTF-16LE string dumps are in [attachments/evidence/strings_focus.txt](attachments/evidence/strings_focus.txt) and [attachments/evidence/strings_utf16le.txt](attachments/evidence/strings_utf16le.txt); disassembly around the indicators is in [attachments/evidence/disassembly_iocs.txt](attachments/evidence/disassembly_iocs.txt).

## Key Findings

- **Flag:** `DrWeb{T1nyFl6}`
- **Stored-order character string:** `WFDreb{T1nyl6}`
- **Reordering vector:** `[2, 3, 0, 4, 5, 6, 7, 8, 9, 10, 1, 11, 12, 13]`
- **Encoding:** each character is represented by its MD5 digest in `.rdata` at file offset `0x181308` (VA `0x140182D08`), 14 entries at stride `0x20`
- **Decoy:** `RHJXZWJDVEYyMDI0a2tra2trZWVlZWVlZXl5eXl5eQ==` → `DrWebCTF2024kkkkkkeeeeeeeyyyyyy` (unused)
- **Sample SHA-256:** `d73a95a6836ef2530eea751f0beababdbd05bce5ae9fa8711e4a26b55b4c3632`
- **Scope:** static analysis only; the source package's `input/` folder contains only a placeholder, while the sample is published at `source/unpacked/RUSTirizeMe_rar/not_a_stealer.exe` (and inside the original `RUSTirizeMe.rar`)

## Lessons Learned

- Small search spaces defeat weak hashing-based obfuscation: MD5 of a single printable character is trivial to invert by brute force.
- Data order in a binary is not necessarily logical order. Cross-referencing `.rdata` with `LEA` instructions in `.text` exposed the permutation that produces the real flag.
- Decoy constants that look like flags should be checked against actual control flow before being accepted. The `DrWebX` hint explicitly warns against forcing clue text into the answer.
- Static analysis of a stealer-like sample is enough to recover indicators and the challenge answer without risking host compromise.
- Build artefacts and placeholder `input/README.txt` files are useful provenance clues: they show what was intentionally excluded from an input folder and prevent false assumptions about reproducibility.

## Defensive Insights

The static indicators match common infostealer tradecraft:

- Accessing `%APPDATA%\Telegram Desktop\tdata` targets Telegram session data.
- Querying `ip-api.com` geolocates the victim/host.
- Posting ZIP data to `http://localhost:777/badguysserver` with a custom `X-STEAL` header resembles a local exfiltration or testing endpoint.
- Reading `MachineGuid` provides a stable host identifier.

Defenders should treat these strings as suspicious when found in unsigned Rust binaries, especially combined with archive creation and outbound HTTP. Controls include restricting access to messenger data directories, monitoring unexpected process access to browser/Telegram storage, blocking unapproved outbound requests, and alerting on binaries importing archive/network functionality without a legitimate business purpose. No live sample was run in this analysis; these are static observations, not confirmed runtime actions.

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

The 591 KB `strings_ascii.txt` dump, the sample binary, and the original `RUSTirizeMe.rar` are published under [source/](source/); the sample was absent from the source package's `input/` directory but is present inside `RUSTirizeMe.rar` and at `source/unpacked/RUSTirizeMe_rar/not_a_stealer.exe`. [attachments/evidence/file_manifest.txt](attachments/evidence/file_manifest.txt) records its hashes and offsets.

## References

- [RFC 1321 — The MD5 Message-Digest Algorithm](https://www.rfc-editor.org/rfc/rfc1321)
- [Microsoft Learn — PE Format](https://learn.microsoft.com/en-us/windows/win32/debug/pe-format)
- [Rust programming language](https://www.rust-lang.org/)

## Original Source

- **Original package:** `RUSTirizeMe-Complete-Writeup/RUSTirizeMe-Complete-Writeup/` (source archive `RUSTirizeMe-Complete-Writeup.zip`).
- **Original language:** Persian.
- **Materials used:** the source package's `writeup.md` and `README.md`, scripts, `run_all.sh`, `requirements.txt`, and evidence text files.
- **Editorial note:** This is a standardized English rewrite. The source package's `input/` folder omitted the executable by design, but the executable is inside its `RUSTirizeMe.rar`, which is published under `source/` together with the unpacked sample. Originals remain unchanged.
