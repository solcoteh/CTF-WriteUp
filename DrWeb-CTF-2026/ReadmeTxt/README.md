# Readme.txt

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering — PE analysis and cryptography (analytical) |
| Difficulty | Not Specified |

> **Provenance note.** The source package says this challenge belongs to the Dr.Web CTF 2026 (1405) event. The `DrWeb2024{...}` wrapper is just the flag format for the challenge. It does not prove the event year. The category and difficulty come from our own analysis. See the [event README](../README.md).

## Challenge Description

The challenge file is `Readme.txt.rar`. It is a RAR archive, and its password is `drweb`. It contains a ransomware-themed scenario:

| Member | Size | Description |
| --- | ---: | --- |
| `encrypted/Crypt.exe` | 218,112 bytes | PE32 x86 executable that encrypts files |
| `encrypted/pQo1eyYCrZfv0ndQhPPDSBqLStF39GKaO2RzHPVa-QWkW0==.encrypted` | 719,270 bytes | Encrypted payload |
| `readme.txt` | 69 bytes | Ransom note |

The note says:

> "ALL OF YOUR FILES WERE ENCRYPTED!!!! P.S. Including the flag, bye!"

The intended path is this: reverse the filename obfuscation and the file-encryption routine. Then recover the encrypted file and read the flag from the recovered PDF. The final flag is:

```text
DrWeb2024{aNy_CryPt0_SchEmE_can_bE_Br0keN_dUe_2_wEAk_keY$,1sn'T_iT?}
```

**Recovery note:** the payload is now decrypted byte-exactly (every byte matches). We recovered the `time()` seed and the private scalar from the weak key generator. The 719,238-byte ciphertext decrypts to a 719,238-byte PDF (Salsa20/8 keeps the length the same). The 733,191-byte `DrWeb_recovered.pdf` from the investigation is a different, re-serialized artifact. It is not the payload plaintext. The decrypted payload is published as [attachments/artifacts/decrypted_payload.pdf](attachments/artifacts/decrypted_payload.pdf).

## Technical Background

- **RAR4 / RAR3 file encryption.** The archive uses RAR4 headers with RAR3 AES-128 file encryption. It uses a per-file salt and the RAR3 SHA-1 key-derivation function (a function that turns a password into a key). After AES-CBC decryption, RAR's compressed streams still need decompression.
- **PE32 static analysis.** `Crypt.exe` is a 32-bit Windows console PE. It has five sections, a PDB path, and KERNEL32 imports. It also resolves `Advapi32.dll`/`SystemFunction036` (`RtlGenRandom`) at runtime.
- **Filename obfuscation.** `Crypt.exe` builds encrypted filenames with a custom Base64 alphabet and an RC4-like S-box/PRGA stream. The alphabet is stored at file offset `0x2fee8` (VA `0x4318e8`). The initial 256-byte S-box is at `0x2ff50` (VA `0x431950`).
- **X25519-based file encryption.** The key generator combines `RtlGenRandom`, `time()`, `srand()`/`rand()`, MD5, and X25519 scalar clamping. Then it derives a stream key through SHA-512 and Salsa20/8.
- **PDF validation.** The decrypted payload is checked as a PDF 1.6 document, by length and SHA-256. Then it is opened with PyMuPDF (`pymupdf`) to extract the flag text.

## Analysis Overview

### 1. Unlock the RAR archive

`Readme.txt.rar` is 821,376 bytes, with SHA-256 `299f58b7...`. The header identifies RAR4 (`52 61 72 21 1A 07 00`) with RAR3 file encryption. Member flags `0x9484` mean the data is password-protected and salted. The compression method is `0x33`, and the salt is `e01e355d3709d4c8`.

The RAR3 KDF (`rarfile.rar3_s2k("drweb", salt)`) runs 16 × 0x4000 = 262,144 SHA-1 iterations. It produces:

```text
AES-128 key: 2541c385dd7c6a8403bb77c68b59bb3e
IV:          ad38a27b4a043a4532e4c4dd114215b9
```

Decrypt AES-CBC, then decompress with libarchive, and you get the three members back. We checked their sizes and CRCs (`Crypt.exe` CRC `18c70d02`, payload CRC `0502bd36`, `readme.txt` CRC `a74adc1f`). The extraction code is [attachments/tools/extract_rar3.py](attachments/tools/extract_rar3.py). Archive details are in [attachments/evidence/archive_listing.json](attachments/evidence/archive_listing.json).

### 2. Analyse `Crypt.exe` statically

`Crypt.exe` is PE32 x86, with ImageBase `0x400000`, entry-point RVA `0xe346`, and SizeOfImage `0x39000`. Its sections include `.text`, `.rdata`, `.data`, `.rsrc`, and `.reloc`. Its imports include KERNEL32, and it resolves `Advapi32.dll`/`SystemFunction036` at runtime. The PDB path is `C:\Crypt\Crypt\Release\Crypt.pdb`. Strings include `<filename to encrypt>` and the appended extension `.encrypted`.

The filename transform uses this custom Base64 alphabet:

```text
0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ+-
```

It also uses an RC4-like S-box/PRGA routine near `0x405652`. If we undo the transform on the payload's filename, we get:

```text
DrWeb2024{VeRy_1mp0rtAnT_f1le}.pdf
```

If we re-encode the result, we get the original filename back (`round-trip: MATCH`; see [attachments/evidence/filename_roundtrip.log](attachments/evidence/filename_roundtrip.log)). **This PDF filename is not the final flag.** The decoder is [attachments/tools/decode_filename.py](attachments/tools/decode_filename.py).

### 3. Reverse the key generator and identify its weakness

The function at `0x4053e0` builds the 32-byte X25519 scalar like this:

1. `RtlGenRandom` (called through `SystemFunction036`) fills the 32-byte buffer.
2. A wrapper at `0x412d9c` calls `time()`.
3. `srand` (`0x4121e7`) seeds the MSVC `rand` implementation (`state = (state * 0x343FD + 0x269EC3) & 0xFFFFFFFF`, output `(state >> 16) & 0x7FFF`).
4. Fourteen `rand()` calls overwrite bytes `scalar[2:16]` with their low bytes.
5. A 16-byte MD5 digest overwrites `scalar[16:32]`.

Only two bytes of the original `RtlGenRandom` output survive. After X25519 clamping (`and al, 0xF8`, `and al, 0x3F`, `or al, 0x40`), only 13 bits of the scalar can still vary. So for one candidate `time()` seed, the generator has at most 8,192 possible states. The disassembly is saved in [attachments/evidence/disasm_keygen.asm](attachments/evidence/disasm_keygen.asm). Constants are summarised in [attachments/evidence/crypto_constants.json](attachments/evidence/crypto_constants.json).

The source analysis records two public keys: the static public key `28b8e9fa1789a67e48bf471940da1a65de0a7cac582de8948c6e99d3ddd97248` and the trailer public key `d2a472655bb1728f1cc24012d4ab72e876c2d7c4e2bb2faa9bfc444fd2e65016`. SHA-512 (`0x40c520`) of the shared secret feeds a Salsa20/8 keystream (`0x40c250`, rotations 7, 9, 13, 18; 8 rounds; 64-byte blocks). The payload timestamp is `2024-10-10 10:10:10`.

The experimental [attachments/tools/probe_seed.py](attachments/tools/probe_seed.py) was tested with seed `1728555010`, and it returned `[NO MATCH]`. The seed was later recovered: `time()` = `1728544210` (2024-10-10 10:10:10 at UTC+03:00). This seed generates the 14 `rand()` low bytes `f140dc63ec656fe010656652f352`. The MD5 tail is `MD5("DrWeb2024{VeRy_1mp0rtAnT_f1le}.pdf") = 128e9b138591456b3c4284918a1ee8e7`. There are 8,192 effective scalars. The one whose public key equals the payload trailer is `6018f140dc63ec656fe010656652f352128e9b138591456b3c4284918a1ee8e7`. The static public key is assembled in `Crypt.exe` at VA `0x4054a2`–`0x4054ea` from eight `mov dword ptr [esp+...], imm32` immediates. It is not stored contiguously.

### 4. Decrypt the payload and extract the flag

`X25519(scalar, static_public_key)` gives the shared secret `142b1c4d8a02e4da01d9ffb44ed766eb8a22580225453f0afec4888bddb32b24`. Its SHA-512 digest is `fbb5f654406588acc7eef4d98df0d7aa9a5ad458e8d4d6211bf0c32c62e31d89...`. The digest supplies the 16-word Salsa20/8 state. The 64-bit little-endian block counter is in words 8–9. XOR the keystream over the 719,238-byte body, and you get a one-page PDF 1.6 of exactly the same length (SHA-256 `999588d0cc9e56a78028716b4ada7455ebe9d2a82fe40a7ed5c987ea5581237a`). PyMuPDF extracts the flag text.

The producer metadata of the recovered PDF is `macOS Версия 10.15.7 (Выпуск 19H2026) Quartz PDFContext, AppendMode 1.1`, with ModDate `D:20241007131236Z00'00'`. The 733,191-byte `DrWeb_recovered.pdf` from the investigation is a different, re-serialized PDF (SHA-256 `32c8b41bb5a9623152d31967847679425833f5524fe9d7f5c8e017c9003156a5`). Its rendered page is [assets/recovered_page.png](assets/recovered_page.png). The byte-exact payload plaintext is published as [attachments/artifacts/decrypted_payload.pdf](attachments/artifacts/decrypted_payload.pdf).

### 5. Verify the chain

[attachments/tools/recover_payload.py](attachments/tools/recover_payload.py) checks every step: the trailer public key, the recovered scalar, the shared secret, the SHA-512 digest, the PDF length and hash, and the flag text. Its summary is recorded in [attachments/evidence/payload_recovery.json](attachments/evidence/payload_recovery.json). The old `run_confirmed.sh`/`verify_artifacts.py` pipeline is unchanged. It is older than the full decryption and only checks the older derived artifacts.

## Key Findings

- **Flag (extracted from the byte-exact decrypted payload):** `DrWeb2024{aNy_CryPt0_SchEmE_can_bE_Br0keN_dUe_2_wEAk_keY$,1sn'T_iT?}`
- **Decoded PDF filename (not the final flag):** `DrWeb2024{VeRy_1mp0rtAnT_f1le}.pdf`
- **RAR3 AES-128 key:** `2541c385dd7c6a8403bb77c68b59bb3e`
- **RAR3 IV:** `ad38a27b4a043a4532e4c4dd114215b9`
- **RAR KDF:** 16 × 0x4000 SHA-1 iterations with salt `e01e355d3709d4c8`
- **Weakness:** 14 time-seeded `rand()` low bytes plus 16 MD5 bytes overwrite all but 2 bytes of a 32-byte `RtlGenRandom` buffer; X25519 clamping leaves 13 effective bits (8,192 states per seed)
- **Recovered `time()` seed:** `1728544210` (2024-10-10 10:10:10 at UTC+03:00)
- **Recovered private scalar:** `6018f140dc63ec656fe010656652f352128e9b138591456b3c4284918a1ee8e7`
- **Shared secret / SHA-512:** `142b1c4d8a02e4da01d9ffb44ed766eb8a22580225453f0afec4888bddb32b24` → `fbb5f654406588acc7eef4d98df0d7aa...`
- **Decrypted payload:** 719,238-byte PDF 1.6, SHA-256 `999588d0cc9e56a78028716b4ada7455ebe9d2a82fe40a7ed5c987ea5581237a`

## Lessons Learned

- In a challenge with many layers, keep the evidence separate. Label confirmed archive facts, inferences from static disassembly, and derived artifacts in different ways.
- If you replace most of a CSPRNG buffer with time-seeded `rand()` output, the key entropy drops a lot. When you estimate entropy, look at the final effective key, after clamping and overwrites.
- RAR3 encryption is not just "decrypt and done". Compression sits under AES. So a full extractor must decrypt the stream, then decompress it with a compatible library.
- Stream ciphers do not change the plaintext length. If a recovered artifact has a different size than the ciphertext, it is not the original plaintext, even if its text looks right. Here the true plaintext is exactly 719,238 bytes. The 733,191-byte PDF was a separate, re-serialized artifact.
- A decoded filename that looks like a flag can be only one step in the puzzle, not the final answer.

## Defensive Insights

- Never overwrite cryptographically secure random bytes with output from a non-cryptographic, time-seeded PRNG. This pattern turns a strong primitive (X25519) into a key generator that can be brute-forced.
- Ransomware analysts should keep both the encrypted payload and any recovered plaintext artifacts, with hashes. Then they should document any gaps between the reverse-engineered decryption model and the observed file. A stream cipher keeps the length. So a size mismatch is a red flag: the artifact may not come from the claimed payload.
- Filename obfuscation with a hard-coded S-box and a custom Base64 alphabet can be reversed from the binary alone. It gives no confidentiality.
- For defenders, one very specific detection is process behaviour that reads `RtlGenRandom` and then overwrites the buffer with `rand()` output. But the broader lesson is to audit key-generation code for entropy loss. Static PE analysis plus a crypto review is safer than running suspected ransomware.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [assets/recovered_page.png](assets/recovered_page.png) | Rendered page of the recovered PDF showing the flag and spider illustration |
| [attachments/tools/recover_payload.py](attachments/tools/recover_payload.py) | Full recovery: seed search, X25519, SHA-512, Salsa20/8, PDF validation |
| [attachments/tools/requirements-recovery.txt](attachments/tools/requirements-recovery.txt) | Dependencies for `recover_payload.py` |
| [attachments/artifacts/decrypted_payload.pdf](attachments/artifacts/decrypted_payload.pdf) | Byte-exact payload plaintext (719,238 bytes, SHA-256 `999588d0...`) |
| [attachments/evidence/payload_recovery.json](attachments/evidence/payload_recovery.json) | Seed, scalar, shared secret, hashes and flag from the recovery run |
| [attachments/tools/extract_rar3.py](attachments/tools/extract_rar3.py) | RAR3 AES decryptor and libarchive decompression wrapper (`rarfile`, `cryptography`, `libarchive`) |
| [attachments/tools/decode_filename.py](attachments/tools/decode_filename.py) | Custom Base64 + PRGA filename decoder with round-trip check |
| [attachments/tools/extract_pdf_flag.py](attachments/tools/extract_pdf_flag.py) | PyMuPDF text extractor and page renderer |
| [attachments/tools/probe_seed.py](attachments/tools/probe_seed.py) | Experimental seed scanner over the 8,192-state scalar space |
| [attachments/tools/verify_artifacts.py](attachments/tools/verify_artifacts.py) | Checks artifact hashes, lengths, and the PDF/payload size gap |
| [attachments/tools/run_confirmed.sh](attachments/tools/run_confirmed.sh) | Confirmed reproduction pipeline |
| [attachments/artifacts/readme.txt](attachments/artifacts/readme.txt) | Extracted ransom note (SHA-256 `fc9e5239...`) |
| [attachments/evidence/archive_listing.json](attachments/evidence/archive_listing.json) | RAR member offsets, sizes, flags, salt, and CRCs |
| [attachments/evidence/crypto_constants.json](attachments/evidence/crypto_constants.json) | Extracted cryptographic constants and keys |
| [attachments/evidence/disasm_keygen.asm](attachments/evidence/disasm_keygen.asm) | Keygen disassembly |
| [attachments/evidence/filename_roundtrip.log](attachments/evidence/filename_roundtrip.log) | Filename decode/encode verification |
| [attachments/evidence/pdf_validation.json](attachments/evidence/pdf_validation.json) | PDF metadata and extracted-text validation |
| [attachments/evidence/pdfinfo.log](attachments/evidence/pdfinfo.log) | `pdfinfo` output and XRef warning |
| [attachments/evidence/verification_run.log](attachments/evidence/verification_run.log) | End-to-end verification log |
| [attachments/evidence/](attachments/evidence/) | Full set of disassembly, string, JSON, log, and hash evidence files |
| [source/](source/) | Original package, full extracted source tree, and recursively unpacked nested archives; file inventory in [source-manifest.tsv](../source-manifest.tsv) |

The original `Readme.txt.rar` is published under [source/](source/) (password `drweb`). So are the complete extracted package and the unpacked RAR contents. The package includes `Crypt.exe`, the encrypted payload, the recovered PDFs in `artifacts/derived/`, and `rar_with_decrypted_compressed_streams.rar`. Text evidence, scripts, the ransom note, and the rendered PNG are also in `attachments/` and `assets/`.

## References

- [RARLAB — RAR technical note](https://www.rarlab.com/technote.htm)
- [rarfile documentation](https://rarfile.readthedocs.io/)
- [libarchive](https://www.libarchive.org/)
- [RFC 7748 — Elliptic Curves for Security (X25519)](https://www.rfc-editor.org/rfc/rfc7748)
- [RFC 1321 — The MD5 Message-Digest Algorithm](https://www.rfc-editor.org/rfc/rfc1321)
- [FIPS 180-4 — Secure Hash Standard (SHA-512)](https://csrc.nist.gov/pubs/fips/180-4/upd1/final)
- [Salsa20 specification](https://cr.yp.to/snuffle.html)
- [Microsoft — `RtlGenRandom` / `SystemFunction036`](https://learn.microsoft.com/en-us/windows/win32/api/ntsecapi/nf-ntsecapi-rtlgenrandom)

## Original Source

- **Original package:** `DrWeb_Writeup_Readme.txt/DrWeb_CTF_Complete_Writeup/` (source archive `DrWeb_Writeup_Readme.txt.zip`).
- **Original language:** Persian.
- **Materials used:** the source package's `writeup.md` and `README.md`, all seven tools, selected evidence files, and `artifacts/readme.txt`.
- **Editorial note:** This is a standardized English rewrite. The source report left the seed/private scalar unrecovered and the payload-to-PDF decryption unproven. This write-up completes both steps and publishes the byte-exact plaintext. The originals remain unchanged in the source archive. Archives, executables, payloads, and PDFs are published under `source/` for archival study.
