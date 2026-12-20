# WhoFramedMontyPython (Unstoppable)

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering — PyInstaller, Python marshal and numeric validation (analytical) |
| Difficulty | Not Specified |

> **Provenance note.** The source package dates the challenge to the Dr.Web CTF 2026 (1405) event window. The `DrWeb2024{...}` wrapper is the challenge flag format and is not evidence of the event year. Category and difficulty are analytical. See the [repository README](../../README.md).

## Challenge Description

The challenge materials preserved in the source package are:

- Media title/hint: `Unstoppable | Sandaru Sathsara (0:46)`
- Archive: `WhoFramedMontyPython.7z`, password `drweb`
- Extracted file: `monty`

The source package names the challenge both **Who Framed Monty Python** and **Unstoppable**. No separate audio or media file was available, and none was needed to recover the flag.

The archive decrypts to `monty`, a stripped x86-64 Linux executable built with PyInstaller. Inside the archive are a small main Python module and a modified PyInstaller bootstrap module. The main module validates the candidate flag in 8-character blocks using a mod/remainder relation, and the bootstrap module patches built-in names to restore constants used by the computation. Reversing and inverting the relation recovers the flag. The flag format is `DrWeb2024{...}`.

The binary was analysed statically; it was not executed on the host.

## Technical Background

- **7z AES + LZMA2.** `WhoFramedMontyPython.7z` is 4,990,306 bytes (SHA-256 `eb03be87c14bbf7c9573887b5539e287f7f952fac52e5988478788d7f81e5013`). Its packed stream is 4,990,160 bytes; AES-256-CBC with `2^19` SHA-256 KDF rounds decrypts it to 4,990,149 bytes, and LZMA2 expands that to 5,081,928 bytes with CRC32 `ad421946`.
- **PyInstaller CArchive.** `monty` is an ELF64 x86-64 stripped executable with a `pydata` section, Python 3.8 runtime (`libpython3.8.so.1.0`), and the standard PyInstaller cookie signature `MEI\x0c\x0b\x0a\x0b\x0e` at offset `5,079,797`. The CArchive starts at `58,068`; the TOC starts at `5,020,065` and is 1,664 bytes long.
- **Python 3.8 marshal.** The main module is stored as a 1,301-byte marshalled code object (`monty`), and `pyiboot02_builtins` is a 1,776-byte marshalled code object containing a custom mapping of compiled `eval`-mode expressions.
- **Block validator.** The main code pads the input to a multiple of 8 characters and splits it into five 8-character blocks. For each block it computes a large integer `a`, then `m = ((a + 17) * 29262) XOR 4529`, and checks `T[i] % m == R[i]`.
- **Builtins hook.** The modified `pyiboot02_builtins` module supplies names `hh`, `jj`, `vv`, `ff`, `gg`, and `tt` executed as Python expressions. The `tt` expression evaluates to `t + 8236`, undoing an earlier `t -= 8236` before the validator uses `T[i]` (the hook exists to complicate direct decompilation, not to change the mathematical check).

## Analysis Overview

1. **Decrypt and extract the 7z archive.** Decrypt `WhoFramedMontyPython.7z` with password `drweb` and LZMA2-decompress the stream to obtain `monty` (5,081,928 bytes, SHA-256 `bc199b6a4b6645a56b2e51c2c90462c9578a6338b3eb062ea2034c4a9d43dc0d`). The reproducible extractor is [attachments/scripts/decrypt_archive.py](attachments/scripts/decrypt_archive.py).

2. **Identify the PyInstaller archive.** ELF inspection shows a stripped x86-64 binary with a `pydata` section and PyInstaller markers. [attachments/scripts/verify_binary.py](attachments/scripts/verify_binary.py) checks the ELF and archive metadata; [attachments/analysis/metadata.md](attachments/analysis/metadata.md) records sizes, hashes, offsets, and 7z parameters. [attachments/scripts/extract_pyinstaller.py](attachments/scripts/extract_pyinstaller.py) parses the CArchive TOC.

   | TOC entry | Offset | Packed | Unpacked | Type |
   | --- | ---: | ---: | ---: | --- |
   | `monty` | 14,529 | 956 | 1,301 | `s` (marshal script) |
   | `pyiboot02_builtins` | 13,324 | 1,205 | 1,776 | `s` (marshal script) |
   | `PYZ-00.pyz` | 4,392,972 | 627,093 | 627,093 | `z` (PYZ archive) |
   | `base_library.zip` | 4,162,811 | 230,161 | 843,887 | `x` (zipped library) |

   The complete 28-entry TOC and cookie facts are in [attachments/analysis/carchive_toc.md](attachments/analysis/carchive_toc.md).

3. **Disassemble the marshalled main module.** [attachments/scripts/dump_marshal38.c](attachments/scripts/dump_marshal38.c) parses Python 3.8 marshal data. The main module's logic is:

   - pad the flag to a multiple of 8 characters with bytes equal to the pad count (`blocks(s, 8)`);
   - require exactly five blocks (40 characters after padding);
   - for each 8-byte block `b`, compute `a = int.from_bytes(b, "big")`, then `m = ((a + 17) * 29262) ^ 4529`, and check `T[i] % m == R[i]` where:

     ```python
     T = [144323128778537246264777,
          110659241038466537352599,
          201272379867681649699817,
          247624349675709870348059,
          245621479647718685476093]
     R = [828385882606,
          1032849381450930,
          1405689420768219826,
          154991326850610,
          9576329706570]
     ```

4. **Explain the builtins hook.** The `pyiboot02_builtins` archive contains a custom name-resolution hook whose decompressed constant map is preserved in [attachments/analysis/hook_blob_decompressed.txt](attachments/analysis/hook_blob_decompressed.txt) (also as [attachments/analysis/builtins_hook_expressions.txt](attachments/analysis/builtins_hook_expressions.txt)). Its entries are compiled expressions, for example `hh = k - 1299438726123`, `jj = 0x15a2bff5 << 32`, `vv = math.sqrt`, `gg = next(ff)`, and `tt = ((t + 8236) // gg) * gg + ((t + 8236) % gg)`. The last expression is mathematically `t + 8236`; it restores the `T[i]` value after the main code subtracts 8,236. The hook does not alter the validator's relation, so the check can be inverted directly.

5. **Invert the relation.** Since each `T[i]` is much larger than its corresponding `R[i]` and `T[i] % m == R[i]`, we have `T[i] = m * q + R[i]`. The source's reverse calculation uses `m = T[i] - R[i]` (equivalently quotient `q = 1`), then:

   ```text
   m = T[i] - R[i]
   a = ((m XOR 4529) // 29262) - 17
   ```

   Division is exact for every row. Each recovered `a` is converted to 8 big-endian bytes. The calculation is tabulated in [attachments/analysis/flag_calculation.md](attachments/analysis/flag_calculation.md):

   | # | `a` (decimal) | Recovered block |
   | ---: | ---: | --- |
   | 1 | `4932100634874884146` | `DrWeb202` |
   | 2 | `3781670426000176181` | `4{17_W45` |
   | 3 | `6878237105401574772` | `_th4t_5t` |
   | 4 | `8462318006996054371` | `up1d_d1c` |
   | 5 | `8393871903429101062` | `t}` followed by six `0x06` padding bytes |

6. **Assemble and validate.** Concatenating the blocks and removing the six `0x06` padding bytes gives:

   ```text
   DrWeb2024{17_W45_th4t_5tup1d_d1ct}
   ```

   The readable validator [attachments/scripts/reconstructed_validator.py](attachments/scripts/reconstructed_validator.py) reimplements `blocks()` and `validate()`; feeding the recovered flag prints `Correct!`. [attachments/scripts/solve.py](attachments/scripts/solve.py) reproduces the inverse calculation. [attachments/scripts/verify_binary.py](attachments/scripts/verify_binary.py) checks that the extracted binary and archive match the recorded hashes.

## Key Findings

- **Flag:** `DrWeb2024{17_W45_th4t_5tup1d_d1ct}` (leetspeak for "it was that stupid dict")
- **Flag length:** 34 characters; padded to 40 bytes with six `0x06` bytes to form five 8-byte blocks
- **Validator relation:** `T[i] % (((int.from_bytes(block, "big") + 17) * 29262) XOR 4529) == R[i]`
- **Inverse:** `block_bytes = (((T[i] - R[i]) XOR 4529) // 29262 - 17).to_bytes(8, "big")`
- **Builtins hook:** `tt` computes `t + 8236`, cancelling the earlier `t -= 8236`; the check reduces to the direct relation above
- **Archive:** 7z AES-256-CBC with `2^19` SHA-256 KDF rounds, LZMA2; ELF output 5,081,928 bytes, CRC32 `ad421946`
- **PyInstaller:** Python 3.8, CArchive cookie at offset `5,079,797`, TOC at `5,020,065`; `monty` marshal 1,301 bytes, `pyiboot02_builtins` 1,776 bytes
- **Validation:** `reconstructed_validator.py` prints `Correct!` for the recovered flag

## Lessons Learned

- PyInstaller adds an extraction layer, not real protection. Locating the cookie, parsing the TOC, and unmarshalling Python 3.8 code objects exposes the validation logic directly.
- Obfuscation through modified bootstrap modules can be reduced to its mathematical effect. Evaluating the `eval` expressions in the constant map showed `tt` simply restores the original `T[i]`.
- When a modular condition has a small known quotient structure, each block can often be inverted algebraically without brute force. Here checking that `m = T[i] - R[i]` divides evenly and inverts to bytes immediately confirms the solution.
- Padding must be removed deliberately. Recovering five 8-byte blocks gave the flag plus six `0x06` bytes, and the block-padding rule explained exactly why.
- Independent reimplementation and a readable validator make the result reproducible without running an untrusted PyInstaller executable.

## Defensive Insights

- PyInstaller packaging and modified bootstrap hooks do not protect secrets or licence checks embedded in client software. Attackers and analysts can extract the bytecode and reconstruct the validator.
- Do not ship sensitive logic as local Python bytecode or numeric constraints; enforce licence or flag checks server-side and use standard cryptographic verification where integrity matters.
- Custom bootstrap hooks that manipulate builtins can complicate debugging, but they also create brittle, hard-to-maintain software. They should not be relied on as a security boundary.
- For defenders, a stripped ELF with a `pydata` section and a `MEI` cookie is a clear PyInstaller indicator. Static extraction is safer than execution, especially for samples containing obfuscated `eval`/builtins logic.
- Monitoring for unusual Python-packaged binaries in Linux environments can help detect commodity tooling or malware, but benign applications use the same packager, so context and hash reputation matter.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [attachments/scripts/decrypt_archive.py](attachments/scripts/decrypt_archive.py) | 7z AES-256-CBC + LZMA2 extractor for `WhoFramedMontyPython.7z` |
| [attachments/scripts/verify_binary.py](attachments/scripts/verify_binary.py) | Archive/ELF hash and metadata verification |
| [attachments/scripts/extract_pyinstaller.py](attachments/scripts/extract_pyinstaller.py) | PyInstaller cookie/TOC parser |
| [attachments/scripts/dump_marshal38.c](attachments/scripts/dump_marshal38.c) | Python 3.8 marshal reader used to inspect code objects |
| [attachments/scripts/reconstructed_validator.py](attachments/scripts/reconstructed_validator.py) | Readable equivalent validator; prints `Correct!` for the flag |
| [attachments/scripts/solve.py](attachments/scripts/solve.py) | Inverts the block relation and assembles the flag |
| [attachments/analysis/carchive_toc.md](attachments/analysis/carchive_toc.md) | Complete CArchive TOC and archive offsets |
| [attachments/analysis/metadata.md](attachments/analysis/metadata.md) | 7z parameters, ELF and marshal metadata |
| [attachments/analysis/flag_calculation.md](attachments/analysis/flag_calculation.md) | Row-by-row inverse calculation |
| [attachments/analysis/hook_blob_decompressed.txt](attachments/analysis/hook_blob_decompressed.txt) | Decompressed builtins-hook constant map |
| [attachments/analysis/builtins_hook_expressions.txt](attachments/analysis/builtins_hook_expressions.txt) | Same hook expressions in text form |
| [attachments/analysis/sha256sums.txt](attachments/analysis/sha256sums.txt) | SHA-256 hashes from the source package |
| [attachments/requirements.txt](attachments/requirements.txt) | Python requirements |
| [source/](source/) | Original package, full extracted source tree, and recursively unpacked nested archives; file inventory in [source-manifest.tsv](../source-manifest.tsv) |
| [assets/.gitkeep](assets/.gitkeep) | Placeholder; the challenge supplied no image assets |

The original `WhoFramedMontyPython.7z`, the complete extracted package (including the `monty` ELF, `PYZ-00.pyz`, Python runtime libraries, marshalled artifacts, and native `.so` modules), and the unpacked archive contents are published under [source/](source/) (password `drweb`). Scripts, analysis text, and logs are also included.

## References

- [PyInstaller — Operating Mode and archive format documentation](https://pyinstaller.org/en/stable/operating-mode.html)
- [Python documentation — `marshal` module](https://docs.python.org/3.8/library/marshal.html)
- [Python documentation — `dis` module](https://docs.python.org/3.8/library/dis.html)
- [7-Zip — 7z format and AES encryption](https://www.7-zip.org/7z.html)
- [ELF specification (System V ABI)](https://refspecs.linuxfoundation.org/elf/elf.pdf)

## Original Source

- **Original package:** `WhoFramedMontyPython_Writeup/WhoFramedMontyPython_Writeup/` (source archive `WhoFramedMontyPython_Writeup.zip`).
- **Original language:** Persian.
- **Materials used:** `README.md`, `scripts/` (6 scripts), `analysis/` (6 files), and `requirements.txt`.
- **Editorial note:** This is a standardized English rewrite. Scripts and analysis files were copied unchanged. Originals remain in the untouched source archive and are published under `source/`, including the 7z archive, ELF, extracted Python runtime files, and binary marshal artifacts.
