# ABitConfused

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering (.NET) |
| Difficulty | Not Specified |

> **Provenance note.** The source package says the challenge is from the Dr.Web CTF 2026 (1405) event. The flag uses the organizers' old `DrWeb{...}` wrapper. See the [event README](../README.md) for the event year and category.

## Challenge Description

The source package keeps the challenge files, but it has no official challenge text. The handout is `ABitConfused.zip`. It contains `ABitConfused/DearApplicants_10.exe`. The flag format in the analysis files is `DrWeb{...}`.

We studied the executable **only by reading it** (static analysis). It was never run on the host. Its .NET metadata, IL, and embedded data are enough to rebuild the flag.

## Technical Background

`DearApplicants_10.exe` is a 32-bit Windows PE file. It has a .NET CLR header, with metadata version `v4.0.30319`. .NET programs keep information about types, fields, methods, and strings in standard ECMA-335 tables. The method bodies are written in Common Intermediate Language (CIL/IL), a low-level .NET code. Because of this, we can read the file and check every field and instruction without running it.

The challenge uses several common .NET tricks to hide the code and stop analysis:

- Method and field names are encoded in Base64. Some names are made by joining several Base64 pieces.
- There is a large `<Module>` type. Its `.cctor` (a constructor that runs at startup) fills an embedded byte array one byte at a time with `stelem.i1`.
- Math operations (`add`, `sub`, `div`, `Math.Abs`) are placed between the byte assignments. They are identities: they do not change the value.
- A raw Deflate payload (compressed data) is unpacked at runtime. It becomes decoy text and strings that fight analysis.
- Helper methods check WMI, running processes, window titles, and debuggers.
- A string decryption helper picks bytes from an embedded blob. It uses the name of the calling method, a stack trace, and an FNV-1a-style hash.
- The flag check uses 69 pairs of `System.Random.Next(min, max)` ranges. It does not compare plaintext directly.

## Analysis Overview

1. **Look at the PE file.** The file is 2,047,488 bytes, PE32/x86, with SHA-256 `ff595e370f44e5ec832a5e5348a37a6c7f60061b4a270c2c4199c9af213ad037`. The CLR header is version 2.5, the metadata is `v4.0.30319`, and the entry point is token `0x06000008` (MethodDef #8).
2. **Parse the metadata tables.** A custom Python parser found 63 type definitions, 9,907 fields, 1,254 method definitions, 66 member references, and 24 stand-alone signatures. Many names decode from Base64, such as `c2V0X1N0ZWFtSURBZGRHcm91cExvYWQ=` → `set_SteamIDAddGroupLoad`. `<Module>` alone has 9,838 field entries.
3. **Look at the string heap and the decoys.** The `#US` heap contains `DrWebCTF2024_challenge_we_wish_you_best_luck_challenger!!`. This looks like a flag, but it is a decoy. The heap also contains tool names (`dnspy`, `ILspy`, `dotpeak`, `Decompile`) that the anti-analysis checks look for.
4. **Rebuild the `.cctor` / MethodDef #2 data.** The module constructor calls MethodDef #2 with length `1120`. That method allocates `byte[1120]` and writes each byte with a separate obfuscated `stelem.i1` expression. We unpack the resulting 1,120 bytes as a raw Deflate stream. This produces 2,298 bytes of fake job-interview text ("Why should we hire you?", "You are hired", and so on). The text is mixed with anti-analysis strings such as `Reflector`, `dnspy`, `Select * from Win32_ComputerSystem`, `VMWARE`, and `VirtualBox`.
5. **Check the anti-analysis and helper methods.** MethodDef #20 uses `ManagementObjectSearcher` for WMI queries. MethodDef #28 checks processes and window titles. MethodDef #29 checks `Debugger.IsAttached`. MethodDef #1 (`unloadPlugins`) computes an FNV-1a-style hash from the name of the caller method. It uses `new StackTrace()` and `GetFrame(1).GetMethod().Name`, then reads a length-prefixed slice from an embedded blob. These routines hide strings and make simple string searches harder. They are not the flag check.
6. **Decode the real flag check.** Entry MethodDef #8 calls MethodDef #12. This method fills the instance array `Bruh` (69 `int[2]` pairs) with 138 `Random.Next(min, max)` calls. Every `min` is a multiple of 16, and every range has width 15 (`max - min == 15`). So the high nibble (the upper half of the byte) of each range endpoint never changes, and the "random" calls encode fixed characters. For each pair, the checker compares the high nibble of the input character with `(pair[0] & 0xF0) >> 4` and the low nibble with `(pair[1] >> 4) & 0x0F`. Each recovered character is `(min1 & 0xF0) | ((min2 & 0xF0) >> 4)`.
7. **Rebuild the flag.** Reading the 69 pairs in order gives the 69-character flag. It ends with `}` from the last range pair `[112, 127)` / `[208, 223)`.

## Key Findings

- **Flag:** `DrWeb{1_h34Rd_y0u_kN0w_d07net_bUT_wH47_4b0u7_51735_1n_D07ru_s36mEn7?}`
- **Challenge file:** `DearApplicants_10.exe` — 2,047,488 bytes, SHA-256 `ff595e370f44e5ec832a5e5348a37a6c7f60061b4a270c2c4199c9af213ad037`.
- **Runtime layout:** 1,120-byte obfuscated byte array → raw Deflate → 2,298-byte decoy/anti-analysis blob.
- **Flag encoding:** The 138 `Random.Next` calls reduce to 69 `[min, max)` pairs. The high nibbles of the endpoints form each character.
- **Decoy string:** `DrWebCTF2024_challenge_we_wish_you_best_luck_challenger!!` — not the flag.
- **Static repos of evidence:** `compressed_blob.bin` (1,120 bytes) and `decompressed_blob.bin` / `decompressed_strings.txt` (2,298 bytes) are kept in the original source package; the text extraction is in `attachments/evidence/`.

## Lessons Learned

- .NET metadata and IL can be read fully without running the program. You do not need to run an obfuscated binary to understand its logic.
- Often it is enough to read the IL of a constructor or an array initializer to find an embedded payload. The extra math can be calculated or simplified.
- "Random" values are not always random in the end. If the range width and alignment are fixed, the output may encode fixed nibbles.
- Fake flags and tool-name strings are common distractions. Always check a candidate against the real comparison logic.
- A helper that builds keys from stack frames is hard to defeat with simple string extraction. But it is still visible in the IL.

## Defensive Insights

- In malware analysis, these are typical anti-analysis behaviours: WMI queries, listing processes and window titles, debugger checks, and string decryption based on stack traces. Defenders should see them as suspicious signs, not as a reason to stop.
- .NET obfuscation (Base64 names, junk math, custom string encryption) makes analysis slower. But it does not keep embedded constants secret. Never put sensitive secrets in a client-side binary, obfuscated or not.
- Detection engineers can flag assemblies that combine all of these: large `<Module>` field tables, repeated `stelem.i1` array construction, raw Deflate inflation, and WMI/debugger checks. Then they can inspect the inflated payload in a sandbox.
- For an unknown executable, static analysis in an isolated environment is still the safest first step.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [attachments/solve.py](attachments/solve.py) | Static PE/CLR metadata parser and full flag solver |
| [attachments/reconstructed_logic.cs](attachments/reconstructed_logic.cs) | Readable reconstruction of the flag-checking logic |
| [attachments/references.md](attachments/references.md) | References collected in the source package |
| [attachments/SAMPLE_OUTPUT.txt](attachments/SAMPLE_OUTPUT.txt) | Expected solver output from the source package |
| [attachments/SHA256SUMS.txt](attachments/SHA256SUMS.txt) | Hashes of the original input files |
| [attachments/requirements.txt](attachments/requirements.txt) | Python requirements (if any) |
| [attachments/evidence/flag.txt](attachments/evidence/flag.txt) | Recovered flag |
| [attachments/evidence/summary.json](attachments/evidence/summary.json) | Machine-readable summary of the analysis |
| [attachments/evidence/method_map.md](attachments/evidence/method_map.md) | Notable methods and their roles |
| [attachments/evidence/random_ranges.csv](attachments/evidence/random_ranges.csv) | The 138 `Random.Next` calls and derived nibbles |
| [attachments/evidence/decompressed_strings.txt](attachments/evidence/decompressed_strings.txt) | Strings from the inflated 2,298-byte blob |
| [attachments/evidence/user_strings.txt](attachments/evidence/user_strings.txt) | User-string heap entries |
| [source/](source/) | Original package, full extracted source tree, and recursively unpacked nested archives; file inventory in [source-manifest.tsv](../source-manifest.tsv) |

The original source package is published under [source/](source/). So is the complete extracted package: `ABitConfused.rar`, `ABitConfused.zip`, `DearApplicants_10.exe`, the raw blobs, and the 522 KB `module_static_fields.csv`. The recursively unpacked archives are there too. The `assets/` directory has only a placeholder, because the challenge had no image assets.

## References

- Microsoft Learn — [Metadata and self-describing components](https://learn.microsoft.com/en-us/dotnet/standard/metadata-and-self-describing-components)
- ECMA-335 — [Common Language Infrastructure (CLI)](https://www.ecma-international.org/publications-and-standards/standards/ecma-335/)
- Microsoft Learn — [`System.Random.Next`](https://learn.microsoft.com/en-us/dotnet/api/system.random.next)
- [ILSpy](https://github.com/icsharpcode/ILSpy) and [dnSpyEx](https://github.com/Heyter/dnSpyEx) — .NET decompilers
- [AsStrongAsFuck](https://github.com/decay88/AsStrongAsFuck) — an obfuscator that the source package mentions as a possible source of the `AsStrongAsBebraAttribute` marker (the exact obfuscator was not confirmed)

## Original Source

- **Original package:** `ABitConfused_Writeup/ABitConfused_Writeup/` (source archive `ABitConfused_Writeup/ABitConfused.rar`).
- **Original language:** Persian. It also has an English `reconstructed_logic.cs` and Python scripts.
- **Materials used:** `README.md`, `solve.py`, `reconstructed_logic.cs`, `references.md`, `SAMPLE_OUTPUT.txt`, `SHA256SUMS.txt`, and the `evidence/` text/JSON/CSV files.
- **Editorial note:** This write-up is an English rewrite of the source report, made to follow one standard format. The original files are unchanged in the source archive. The executable and binary blobs from the original package are published under `source/` for study and archiving.
