# SmallMac

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering — macOS Mach-O and authenticated encryption (analytical) |
| Difficulty | Not Specified |

> **Provenance note.** The source package puts this challenge in the Dr.Web CTF 2026 (1405) event window. The `DrWeb2024{...}` wrapper is only the flag format. It is not proof of the event year. The category and difficulty come from analysis. See the [event README](../README.md).

## Challenge Description

The handout `SmallMac.zip` is a WinZip AES-256 archive. It is protected with the password `drweb`. It holds a macOS application bundle named `CTF.app`. The main executable is the x86-64 Mach-O binary:

```text
CTF.app/Contents/MacOS/CTF
```

The app has two separate authenticated-encryption paths:

- an **AES-GCM** path that decrypts to a decoy flag
- a **ChaCha20-Poly1305** path that decrypts to the real challenge flag

We analysed the binary statically (we read it and did not run it). We did not run it on macOS. The accepted flag format is `DrWeb2024{...}`.

## Technical Background

- **WinZip AES.** The outside archive uses WinZip AES-256 with AE-2 authentication. So the correct password must pass two checks before decompression: the 2-byte password verifier and the 10-byte HMAC.
- **macOS app bundle.** `CTF.app` has the usual `Contents/` layout: `MacOS/CTF`, `Info.plist`, `Resources/` (including `AppIcon.icns`, `Assets.car`, `CTF.momd`,`CTF.omo`, `VersionInfo.plist`), and `_CodeSignature/CodeResources`.
- **Mach-O and CryptoKit.** The executable links Apple's CryptoKit framework. The SHA-256, AES-GCM, and ChaCha20-Poly1305 symbols are visible in the import table and the disassembly.
- **One key, two nonces.** Both decryption paths use the same 32-byte key. The key is the SHA-256 hash of an ASCII seed. Each path has its own nonce, ciphertext, and authentication tag.

## Analysis Overview

1. **Extract the WinZip AES archive.** With the password `drweb`, the archive gives us `CTF.app`. [attachments/extract_winzip_aes.py](attachments/extract_winzip_aes.py) does the WinZip AES extraction directly. The archive contents and sizes are in [attachments/evidence/archive_inventory.txt](attachments/evidence/archive_inventory.txt).

2. **Describe the bundle and the executable.** Key metadata:

   | Field | Value |
   | --- | --- |
   | Executable path | `CTF.app/Contents/MacOS/CTF` |
   | Executable size | 107,536 bytes |
   | Architecture | Mach-O x86-64 |
   | Bundle identifier | `drweb.CTF` |
   | Minimum system version | 14.5 |
   | Xcode version | 1540 |
   | Resources | `AppIcon.icns`, `Assets.car`, `CTF.momd/CTF.mom`, `CTF.omo`, `VersionInfo.plist`, `_CodeSignature/CodeResources` |

   The full metadata and hashes are in [attachments/evidence/metadata.txt](attachments/evidence/metadata.txt), [attachments/evidence/archive_inventory.txt](attachments/evidence/archive_inventory.txt), and [attachments/evidence/hashes.sha256](attachments/evidence/hashes.sha256).

3. **Find the crypto routines.** Static disassembly and import inspection show CryptoKit calls for SHA-256, AES-GCM, and ChaCha20-Poly1305. The relevant disassembly is in [attachments/evidence/crypto_disassembly.txt](attachments/evidence/crypto_disassembly.txt), and the relevant strings are in [attachments/evidence/relevant_strings.txt](attachments/evidence/relevant_strings.txt).

4. **Derive the key.** The binary computes SHA-256 over the ASCII seed:

   ```text
   NotFlag{from_DrWeb_with_love}
   ```

   The result is a 32-byte key:

   ```text
   c6d6c074e8dbf58a77f40a5180eabbaefdb5cb2c531aa5fe6bdc856304db4dee
   ```

5. **Decrypt the AES-GCM path (decoy).** Here the nonce is the constant labelled `uint64_const`. The AES-GCM ciphertext

   ```text
   311a70d1f2ec7e83c6b56b1418500409f74581657ae6399fcb0afa100a46259b484723c2d7eedd43
   ```

   with tag

   ```text
   6a73fca12d69e8852c89e95b6d35db0b
   ```

   passes authentication and decrypts to:

   ```text
   NotFlag{who_the_hell_put_this_one_here?}
   ```

   This is a deliberate decoy. It is valid ciphertext under the same key, but it starts with `NotFlag`, not the challenge wrapper.

6. **Decrypt the ChaCha20-Poly1305 path (real flag).** Here the nonce is the constant labelled `int128_const`. The ChaCha20-Poly1305 ciphertext

   ```text
   7dfef6cb99642e5e26447dd64a448224ea759af3aaf0c70e0d84387d13
   ```

   with tag

   ```text
   311699c71778094e5e33a6b00c3ff0b7
   ```

   passes authentication and decrypts to:

   ```text
   DrWeb2024{T1m3_7o_G3t_5w1F7y}
   ```

7. **Check with the standalone solver.** [attachments/solve.py](attachments/solve.py) reproduces both paths offline. It derives the SHA-256 key, verifies and decrypts both AEAD ciphertexts, reports the decoy, and prints the real flag. The source package gives this expected output:

   ```text
   [+] Seed       : NotFlag{from_DrWeb_with_love}
   [+] SHA-256 key: c6d6c074e8dbf58a77f40a5180eabbaefdb5cb2c531aa5fe6bdc856304db4dee

   [+] AES-GCM plaintext (decoy):
   NotFlag{who_the_hell_put_this_one_here?}

   [+] ChaCha20-Poly1305 plaintext (real flag):
   DrWeb2024{T1m3_7o_G3t_5w1F7y}
   ```

## Key Findings

- **Flag:** `DrWeb2024{T1m3_7o_G3t_5w1F7y}`
- **Decoy plaintext:** `NotFlag{who_the_hell_put_this_one_here?}`
- **Seed:** `NotFlag{from_DrWeb_with_love}`
- **SHA-256 key:** `c6d6c074e8dbf58a77f40a5180eabbaefdb5cb2c531aa5fe6bdc856304db4dee`
- **Decoy path:** AES-GCM with nonce constant `uint64_const`, tag `6a73fca12d69e8852c89e95b6d35db0b`
- **Real path:** ChaCha20-Poly1305 with nonce constant `int128_const`, tag `311699c71778094e5e33a6b00c3ff0b7`
- **Bundle identifier:** `drweb.CTF`; executable 107,536 bytes Mach-O x86-64

## Lessons Learned

- Two ciphertexts can both authenticate correctly under the same key. The valid flag must match the required wrapper and come from the intended code path. Being decryptable is not enough.
- AEAD tags make it easy to check that the nonce, ciphertext, and tag constants are complete and copied correctly. Both paths authenticate before we trust the plaintext.
- Apple's CryptoKit calls are visible in static Mach-O analysis. So we can verify offline, without macOS.
- The seed itself looks like a flag (`NotFlag{...}`), but it is only used to derive the key. It is a mistake to treat every flag-shaped string as the answer.
- Keep the exact constant names (`uint64_const`, `int128_const`). They help you match disassembly operands to the solver inputs.

## Defensive Insights

- Do not hide a secret in a macOS app by deriving a key from a constant seed. Static analysis reveals the seed and the ciphertext/tag constants.
- A decoy path can fool automatic scanners that look for `Flag{`-like patterns. Validation should check the official wrapper and the control flow around it.
- Programs on the user's computer should not contain licence keys or secret data. If you need local encryption, use keys protected by Keychain or storage backed by hardware. Do not hard-code the key material.
- For defenders: an unsigned or ad-hoc app bundle with unusual CryptoKit imports is worth a static review before you run it. This is even more true with two AEAD paths side by side. On real systems, always check bundle signatures and notarization.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [attachments/solve.py](attachments/solve.py) | Offline solver reproducing both AES-GCM decoy and ChaCha20-Poly1305 flag paths |
| [attachments/extract_winzip_aes.py](attachments/extract_winzip_aes.py) | WinZip AES-256 archive extractor |
| [attachments/analyze.sh](attachments/analyze.sh) | Helper for static inspection commands |
| [attachments/requirements.txt](attachments/requirements.txt) | Python requirements (cryptography) |
| [attachments/evidence/archive_inventory.txt](attachments/evidence/archive_inventory.txt) | Archive and app-bundle inventory |
| [attachments/evidence/crypto_disassembly.txt](attachments/evidence/crypto_disassembly.txt) | Disassembly around CryptoKit calls and constants |
| [attachments/evidence/metadata.txt](attachments/evidence/metadata.txt) | Info.plist and bundle metadata |
| [attachments/evidence/relevant_strings.txt](attachments/evidence/relevant_strings.txt) | Relevant extracted strings |
| [attachments/evidence/strings_full.txt](attachments/evidence/strings_full.txt) | Full string listing included in the package |
| [attachments/evidence/hashes.sha256](attachments/evidence/hashes.sha256) | SHA-256 hashes of extracted files |
| [source/](source/) | Original package, full extracted source tree, and recursively unpacked nested archives; file inventory in [source-manifest.tsv](../source-manifest.tsv) |
| [assets/.gitkeep](assets/.gitkeep) | Placeholder; the challenge supplied no standalone image assets |

The original `SmallMac.zip`, the full extracted package (including the `CTF.app` bundle, the Mach-O executable, resources, and the 393 KB `disassembly_full.txt`), and the unpacked app bundle are in [source/](source/) (password `drweb`).

## References

- [RFC 8439 — ChaCha20 and Poly1305 for IETF Protocols](https://www.rfc-editor.org/rfc/rfc8439)
- [NIST SP 800-38D — Galois/Counter Mode (GCM)](https://csrc.nist.gov/pubs/sp/800/38/d/final)
- [Apple Developer Documentation — CryptoKit](https://developer.apple.com/documentation/cryptokit)
- [PKWARE — APPNOTE.TXT (WinZip AES)](https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT)

## Original Source

- **Original package:** `SmallMac_CTF_Writeup/SmallMac_CTF_Writeup/` (source archive `SmallMac_CTF_Writeup.zip`).
- **Original language:** Persian.
- **Materials used:** the source package's `writeup.md`, `solve.py`, `extract_winzip_aes.py`, `analyze.sh`, `requirements.txt`, and selected evidence text files.
- **Editorial note:** This is a standard English rewrite. Scripts and evidence were copied unchanged. Binaries, app resources, and the original archives are also in `source/` for archival study.
