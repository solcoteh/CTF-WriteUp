# ABitConfused

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering (.NET) |
| Difficulty | Not Specified |

> **Provenance note.** The source package dates the challenge to the Dr.Web CTF 2026 (1405) event window. The flag uses the organizers' reused `DrWeb{...}` wrapper. See the [repository README](../../README.md) for event-year and category provenance.

## Challenge Description

The source package preserves the challenge files but not a formal challenge statement. The handout is `ABitConfused.zip`, which contains `ABitConfused/DearApplicants_10.exe`. The flag format shown in the analysis materials is `DrWeb{...}`.

The executable was analysed **statically only**; it was never run on the host. Its .NET metadata, IL, and embedded data are sufficient to reconstruct the flag.

## Technical Background

`DearApplicants_10.exe` is a 32-bit Windows PE with a .NET CLR header (metadata version `v4.0.30319`). .NET assemblies store type, field, method, and string metadata in standardized ECMA-335 tables, and the method bodies are Common Intermediate Language (CIL/IL) bytecode. This makes it possible to parse the file and inspect every field and instruction without executing it.

The challenge combines several common .NET obfuscation and anti-analysis techniques:

- Base64-encoded method and field names, sometimes formed by concatenating several Base64 fragments.
- A large `<Module>` type whose `.cctor` initializes an embedded byte array one byte at a time with `stelem.i1`.
- Arithmetic identities (`add`, `sub`, `div`, `Math.Abs`) inserted between byte assignments.
- A raw Deflate payload inflated at runtime into decoy text and anti-analysis strings.
- WMI, process/window-title, and debugger checks in helper methods.
- A string decryption helper that uses the calling method's name, a stack trace, and an FNV-1a-style hash to select bytes from an embedded blob.
- Flag checking implemented through 69 pairs of `System.Random.Next(min, max)` ranges rather than a plaintext comparison.

## Analysis Overview

1. **Fingerprint the PE.** The file is 2,047,488 bytes, PE32/x86, with SHA-256 `ff595e370f44e5ec832a5e5348a37a6c7f60061b4a270c2c4199c9af213ad037`. The CLR header is version 2.5, metadata is `v4.0.30319`, and the entry point is token `0x06000008` (MethodDef #8).
2. **Parse the metadata tables.** A custom Python parser identified 63 type definitions, 9,907 fields, 1,254 method definitions, 66 member references, and 24 stand-alone signatures. Many names decode from Base64, such as `c2V0X1N0ZWFtSURBZGRHcm91cExvYWQ=` → `set_SteamIDAddGroupLoad`. `<Module>` alone has 9,838 field entries.
3. **Inspect the string heap and decoys.** The `#US` heap contains `DrWebCTF2024_challenge_we_wish_you_best_luck_challenger!!`, which looks like a flag but is a decoy. It also contains tool names (`dnspy`, `ILspy`, `dotpeak`, `Decompile`) used by anti-analysis checks.
4. **Reconstruct the `.cctor` / MethodDef #2 data.** The module constructor calls MethodDef #2 with length `1120`. That method allocates `byte[1120]` and writes each byte with a separately obfuscated `stelem.i1` expression. Inflating the resulting 1,120 bytes as a raw Deflate stream produces 2,298 bytes of fake job-interview text ("Why should we hire you?", "You are hired", and so on), interleaved with anti-analysis strings such as `Reflector`, `dnspy`, `Select * from Win32_ComputerSystem`, `VMWARE`, and `VirtualBox`.
5. **Review the anti-analysis and helper methods.** MethodDef #20 uses `ManagementObjectSearcher` for WMI queries; MethodDef #28 checks processes and window titles; MethodDef #29 checks `Debugger.IsAttached`. MethodDef #1 (`unloadPlugins`) computes an FNV-1a-style hash from the caller method name using `new StackTrace()` and `GetFrame(1).GetMethod().Name`, then reads a length-prefixed slice from an embedded blob. These routines hide strings and impede naive string searches; they are not the flag check.
6. **Decode the real flag check.** Entry MethodDef #8 calls MethodDef #12, which fills the instance array `Bruh` (69 `int[2]` pairs) using 138 `Random.Next(min, max)` calls. Every `min` is a multiple of 16 and every range has width 15 (`max - min == 15`). Consequently, the high nibble of each range endpoint is stable and the "random" calls encode deterministic characters. For each pair, the checker compares the high nibble of the input character with `(pair[0] & 0xF0) >> 4` and the low nibble with `(pair[1] >> 4) & 0x0F`. Each recovered character is `(min1 & 0xF0) | ((min2 & 0xF0) >> 4)`.
7. **Rebuild the flag.** Reading the 69 pairs in order yields the 69-character flag, ending with `}` from the final range pair `[112, 127)` / `[208, 223)`.

## Key Findings

- **Flag:** `DrWeb{1_h34Rd_y0u_kN0w_d07net_bUT_wH47_4b0u7_51735_1n_D07ru_s36mEn7?}`
- **Challenge file:** `DearApplicants_10.exe` — 2,047,488 bytes, SHA-256 `ff595e370f44e5ec832a5e5348a37a6c7f60061b4a270c2c4199c9af213ad037`.
- **Runtime layout:** 1,120-byte obfuscated byte array → raw Deflate → 2,298-byte decoy/anti-analysis blob.
- **Flag encoding:** 138 `Random.Next` calls collapse to 69 `[min, max)` pairs; the high nibbles of the endpoints form each character.
- **Decoy string:** `DrWebCTF2024_challenge_we_wish_you_best_luck_challenger!!` — not the flag.
- **Static repos of evidence:** `compressed_blob.bin` (1,120 bytes) and `decompressed_blob.bin` / `decompressed_strings.txt` (2,298 bytes) are retained in the original source package; the text extraction is included in `attachments/evidence/`.

## Lessons Learned

- .NET metadata and IL are fully inspectable statically; an obfuscated binary does not need to be executed to recover its logic.
- Reading the IL of a constructor or array initializer is often enough to uncover an embedded payload; the arithmetic noise can be evaluated or symbolically simplified.
- "Random" values are not necessarily random in effect. When the range width and alignment are fixed, the output may encode fixed nibbles.
- Decoy flags and tool-name strings are common distractions; every candidate should be validated against the actual comparison logic.
- A helper that derives keys from stack frames is resistant to simple string extraction but still visible in the IL.

## Defensive Insights

- From a malware-analysis perspective, WMI queries, process/window-title enumeration, debugger checks, and stack-trace-based string decryption are typical anti-analysis behaviours. Defenders should treat their presence as suspicious rather than as a reason to stop analysis.
- .NET obfuscation (renamed Base64 identifiers, arithmetic junk, custom string encryption) raises the cost of analysis but does not provide confidentiality of embedded constants. Sensitive secrets should never be embedded in client-side binaries, obfuscated or otherwise.
- Detection engineers can flag assemblies that combine large `<Module>` field tables, repeated `stelem.i1` array construction, raw Deflate inflation, and WMI/debugger checks, then inspect the inflated payload in a sandbox.
- Static analysis in an isolated environment remains the safest first step for unknown executables.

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

The original source package, the complete extracted package (including `ABitConfused.rar`, `ABitConfused.zip`, `DearApplicants_10.exe`, the raw blobs, and the 522 KB `module_static_fields.csv`), and the recursively unpacked archives are published under [source/](source/). The `assets/` directory contains only a placeholder because the challenge provided no image assets.

## References

- Microsoft Learn — [Metadata and self-describing components](https://learn.microsoft.com/en-us/dotnet/standard/metadata-and-self-describing-components)
- ECMA-335 — [Common Language Infrastructure (CLI)](https://www.ecma-international.org/publications-and-standards/standards/ecma-335/)
- Microsoft Learn — [`System.Random.Next`](https://learn.microsoft.com/en-us/dotnet/api/system.random.next)
- [ILSpy](https://github.com/icsharpcode/ILSpy) and [dnSpyEx](https://github.com/Heyter/dnSpyEx) — .NET decompilers
- [AsStrongAsFuck](https://github.com/decay88/AsStrongAsFuck) — obfuscator referenced by the source package as a possible source of the `AsStrongAsBebraAttribute` marker (the exact obfuscator was not conclusively identified)

## Original Source

- **Original package:** `ABitConfused_Writeup/ABitConfused_Writeup/` (source archive `ABitConfused_Writeup/ABitConfused.rar`).
- **Original language:** Persian, with an English `reconstructed_logic.cs` and Python scripts.
- **Materials used:** `README.md`, `solve.py`, `reconstructed_logic.cs`, `references.md`, `SAMPLE_OUTPUT.txt`, `SHA256SUMS.txt`, and the `evidence/` text/JSON/CSV files.
- **Editorial note:** This write-up is an English rewrite and standardization of the source report. The original files are unchanged in the source archive. The executable and binary blobs from the original package are published under `source/` for archival study.
