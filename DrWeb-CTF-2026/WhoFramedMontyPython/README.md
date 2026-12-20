# WhoFramedMontyPython (Unstoppable)

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering — PyInstaller, Python marshal and numeric validation (analytical) |
| Difficulty | Not Specified |

> **Where this comes from.** The source package says the challenge was from the Dr.Web CTF 2026 (1405) event. The `DrWeb2024{...}` wrapper is just the flag format. It does not show the event year. The category and difficulty come from our analysis. See the [event README](../README.md).

## Challenge Description

The challenge materials preserved in the source package are:

- Media title/hint: `Unstoppable | Sandaru Sathsara (0:46)`
- Archive: `WhoFramedMontyPython.7z`, password `drweb`
- Extracted file: `monty`

The source package calls the challenge both **Who Framed Monty Python** and **Unstoppable**. There was no separate audio or media file. We did not need one to recover the flag.

The archive decrypts to `monty`. This is a stripped x86-64 Linux executable. Stripped means it has no symbol names. It was built with PyInstaller, a tool that packs Python programs into binaries. Inside are a small main Python module and a modified PyInstaller bootstrap module. The main module checks the candidate flag in 8-character blocks using a mod/remainder relation. Mod gives the remainder after division. The bootstrap module patches built-in names to restore constants used by the computation. We reverse the relation and invert it to recover the flag. The flag format is `DrWeb2024{...}`.

We analysed the binary statically. We did not execute it on the host.

## Technical Background

- **7z AES + LZMA2.** `WhoFramedMontyPython.7z` is 4,990,306 bytes (SHA-256 `eb03be87c14bbf7c9573887b5539e287f7f952fac52e5988478788d7f81e5013`). Its packed (compressed) stream is 4,990,160 bytes. AES-256-CBC with `2^19` SHA-256 KDF rounds decrypts it to 4,990,149 bytes. A KDF turns a password into a key. LZMA2 expands that to 5,081,928 bytes with CRC32 `ad421946`.
- **PyInstaller CArchive.** `monty` is an ELF64 x86-64 stripped executable with a `pydata` section. ELF is the Linux executable format. It has a Python 3.8 runtime (`libpython3.8.so.1.0`) and the standard PyInstaller cookie signature `MEI\x0c\x0b\x0a\x0b\x0e` at offset `5,079,797`. The CArchive starts at `58,068`. The TOC (table of contents) starts at `5,020,065` and is 1,664 bytes long.
- **Python 3.8 marshal.** The main module is stored as a 1,301-byte marshalled code object (`monty`). Marshal is Python's binary format for code objects. `pyiboot02_builtins` is a 1,776-byte marshalled code object. It contains a custom mapping of compiled `eval`-mode expressions.
- **Block validator.** The main code pads the input to a multiple of 8 characters. It splits the input into five 8-character blocks. For each block it computes a large integer `a`. Then `m = ((a + 17) * 29262) XOR 4529`. Finally it checks `T[i] % m == R[i]`. XOR is a bit operation that compares bits.
- **Builtins hook.** The modified `pyiboot02_builtins` module supplies names `hh`, `jj`, `vv`, `ff`, `gg`, and `tt`. They run as Python expressions. The `tt` expression evaluates to `t + 8236`. This undoes an earlier `t -= 8236` before the validator uses `T[i]`. The hook makes direct decompilation harder. It does not change the mathematical check. Decompilation means turning code back into a higher-level form.

## Analysis Overview

1. **Decrypt and extract the 7z archive.** Decrypt `WhoFramedMontyPython.7z` with password `drweb`. Then LZMA2-decompress the stream to get `monty` (5,081,928 bytes, SHA-256 `bc199b6a4b6645a56b2e51c2c90462c9578a6338b3eb062ea2034c4a9d43dc0d`). The extractor that reproduces this is [attachments/scripts/decrypt_archive.py](attachments/scripts/decrypt_archive.py).

2. **Identify the PyInstaller archive.** ELF inspection shows a stripped x86-64 binary with a `pydata` section and PyInstaller markers. [attachments/scripts/verify_binary.py](attachments/scripts/verify_binary.py) checks the ELF and archive metadata. [attachments/analysis/metadata.md](attachments/analysis/metadata.md) records sizes, hashes, offsets, and 7z parameters. [attachments/scripts/extract_pyinstaller.py](attachments/scripts/extract_pyinstaller.py) parses the CArchive TOC.

   | TOC entry | Offset | Packed | Unpacked | Type |
   | --- | ---: | ---: | ---: | --- |
   | `monty` | 14,529 | 956 | 1,301 | `s` (marshal script) |
   | `pyiboot02_builtins` | 13,324 | 1,205 | 1,776 | `s` (marshal script) |
   | `PYZ-00.pyz` | 4,392,972 | 627,093 | 627,093 | `z` (PYZ archive) |
   | `base_library.zip` | 4,162,811 | 230,161 | 843,887 | `x` (zipped library) |

   All 28 TOC entries and the cookie facts are in [attachments/analysis/carchive_toc.md](attachments/analysis/carchive_toc.md).

3. **Disassemble the marshalled main module.** [attachments/scripts/dump_marshal38.c](attachments/scripts/dump_marshal38.c) parses Python 3.8 marshal data. The main module works like this:

   - add padding to the flag until its length is a multiple of 8. Each pad byte equals the pad count (`blocks(s, 8)`).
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

4. **Explain the builtins hook.** The `pyiboot02_builtins` archive contains a custom hook that resolves names. Its decompressed constant map is in [attachments/analysis/hook_blob_decompressed.txt](attachments/analysis/hook_blob_decompressed.txt). It is also in [attachments/analysis/builtins_hook_expressions.txt](attachments/analysis/builtins_hook_expressions.txt). The entries are compiled expressions. For example, `hh = k - 1299438726123`, `jj = 0x15a2bff5 << 32`, `vv = math.sqrt`, `gg = next(ff)`, and `tt = ((t + 8236) // gg) * gg + ((t + 8236) % gg)`. The last expression is mathematically `t + 8236`. It restores `T[i]` after the main code subtracts 8,236. The hook does not change the validator's relation, so we can invert the check directly.

5. **Invert the relation.** Each `T[i]` is much larger than its `R[i]`, and `T[i] % m == R[i]`. So `T[i] = m * q + R[i]`. The source's reverse calculation uses `m = T[i] - R[i]` (the same as quotient `q = 1`). Then:

   ```text
   m = T[i] - R[i]
   a = ((m XOR 4529) // 29262) - 17
   ```

   Division is exact for every row. We convert each recovered `a` to 8 big-endian bytes. The calculation is in a table in [attachments/analysis/flag_calculation.md](attachments/analysis/flag_calculation.md):

   | # | `a` (decimal) | Recovered block |
   | ---: | ---: | --- |
   | 1 | `4932100634874884146` | `DrWeb202` |
   | 2 | `3781670426000176181` | `4{17_W45` |
   | 3 | `6878237105401574772` | `_th4t_5t` |
   | 4 | `8462318006996054371` | `up1d_d1c` |
   | 5 | `8393871903429101062` | `t}` followed by six `0x06` padding bytes |

6. **Assemble and validate.** Join the blocks and remove the six `0x06` padding bytes. This gives:

   ```text
   DrWeb2024{17_W45_th4t_5tup1d_d1ct}
   ```

   The readable validator [attachments/scripts/reconstructed_validator.py](attachments/scripts/reconstructed_validator.py) reimplements `blocks()` and `validate()`. When we feed it the recovered flag, it prints `Correct!`. [attachments/scripts/solve.py](attachments/scripts/solve.py) reproduces the inverse calculation. [attachments/scripts/verify_binary.py](attachments/scripts/verify_binary.py) checks that the extracted binary and archive match the recorded hashes.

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

- PyInstaller adds an extraction layer, but it is not real protection. Find the cookie, parse the TOC, and unmarshal Python 3.8 code objects. This shows the validation logic directly. Unmarshal means turning marshalled data back into code objects.
- Obfuscation in modified bootstrap modules can be reduced to its math effect. We evaluated the `eval` expressions in the constant map. They showed that `tt` simply restores the original `T[i]`.
- A modular condition with a small known quotient structure can often be inverted algebraically for each block, without brute force. Here we checked that `m = T[i] - R[i]` divides evenly and inverts to bytes. That confirmed the solution at once.
- Padding must be removed on purpose. Five 8-byte blocks gave the flag plus six `0x06` bytes. The block-padding rule explained exactly why.
- Independent reimplementation and a readable validator let us reproduce the result without running an untrusted PyInstaller executable.

## Defensive Insights

- PyInstaller packaging and modified bootstrap hooks do not protect secrets or licence checks inside client software. Attackers and analysts can extract the bytecode and rebuild the validator.
- Do not ship sensitive logic as local Python bytecode or numeric constraints. Enforce licence or flag checks on a server. Use standard cryptographic verification when integrity matters.
- Custom bootstrap hooks that change builtins can make debugging harder. They also make software brittle and hard to maintain. Do not rely on them as a security boundary. Brittle means easy to break.
- For defenders, a stripped ELF with a `pydata` section and a `MEI` cookie is a clear PyInstaller sign. Static extraction is safer than running it, especially for samples with obfuscated `eval`/builtins logic.
- Watching for unusual Python-packaged binaries on Linux can help detect common tooling or malware. But good applications use the same packager, so context and hash reputation matter.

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

The original `WhoFramedMontyPython.7z` is in [source/](source/) (password `drweb`), along with the full extracted package and the unpacked archive contents. The package includes the `monty` ELF, `PYZ-00.pyz`, Python runtime libraries, marshalled artifacts, and native `.so` modules. Scripts, analysis text, and logs are also included.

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
- **Editorial note:** This is a standardized English rewrite. Scripts and analysis files are copied unchanged. The originals are in the untouched source archive under `source/`. They include the 7z archive, ELF, extracted Python runtime files, and binary marshal artifacts.
