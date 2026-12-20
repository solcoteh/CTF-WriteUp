# SmallMac

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering — macOS Mach-O and authenticated encryption (analytical) |
| Difficulty | Not Specified |

> **Provenance note.** The source package dates the challenge to the Dr.Web CTF 2026 (1405) event window. The `DrWeb2024{...}` wrapper is the challenge flag format and is not evidence of the event year. Category and difficulty are analytical. See the [repository README](../../README.md).

## Challenge Description

The handout `SmallMac.zip` is a WinZip AES-256 archive protected with the password `drweb`. It contains a macOS application bundle named `CTF.app`. The main executable is the x86-64 Mach-O binary:

```text
CTF.app/Contents/MacOS/CTF
```

The app contains two independent authenticated-encryption paths:

- an **AES-GCM** path that decrypts to a decoy flag, and
- a **ChaCha20-Poly1305** path that decrypts to the real challenge flag.

The binary was analysed statically; it was not executed on macOS. The accepted flag format is `DrWeb2024{...}`.

## Technical Background

- **WinZip AES.** The outer archive uses WinZip AES-256 with AE-2 authentication, so the correct password must be verified against the 2-byte password verifier and 10-byte HMAC before decompression.
- **macOS app bundle.** `CTF.app` has a standard `Contents/` layout: `MacOS/CTF`, `Info.plist`, `Resources/` (including `AppIcon.icns`, `Assets.car`, `CTF.momd`,`CTF.omo`, `VersionInfo.plist`), and `_CodeSignature/CodeResources`.
- **Mach-O and CryptoKit.** The executable links Apple's CryptoKit framework, where the SHA-256, AES-GCM, and ChaCha20-Poly1305 symbols are visible in the import table and disassembly.
- **Single key, two nonces.** Both decryption paths use the same 32-byte key, the SHA-256 digest of an ASCII seed. Each path has its own nonce, ciphertext, and authentication tag.

## Analysis Overview

1. **Extract the WinZip AES archive.** Using the password `drweb`, the archive yields `CTF.app`. [attachments/extract_winzip_aes.py](attachments/extract_winzip_aes.py) implements the WinZip AES extraction directly. Archive contents and sizes are recorded in [attachments/evidence/archive_inventory.txt](attachments/evidence/archive_inventory.txt).

2. **Fingerprint the bundle and executable.** Key metadata:

   | Field | Value |
   | --- | --- |
   | Executable path | `CTF.app/Contents/MacOS/CTF` |
   | Executable size | 107,536 bytes |
   | Architecture | Mach-O x86-64 |
   | Bundle identifier | `drweb.CTF` |
   | Minimum system version | 14.5 |
   | Xcode version | 1540 |
   | Resources | `AppIcon.icns`, `Assets.car`, `CTF.momd/CTF.mom`, `CTF.omo`, `VersionInfo.plist`, `_CodeSignature/CodeResources` |

   Full metadata and hashes are in [attachments/evidence/metadata.txt](attachments/evidence/metadata.txt), [attachments/evidence/archive_inventory.txt](attachments/evidence/archive_inventory.txt), and [attachments/evidence/hashes.sha256](attachments/evidence/hashes.sha256).

3. **Locate the cryptographic routines.** Static disassembly and import inspection identify CryptoKit calls for SHA-256, AES-GCM, and ChaCha20-Poly1305. Relevant disassembly is in [attachments/evidence/crypto_disassembly.txt](attachments/evidence/crypto_disassembly.txt) and relevant strings in [attachments/evidence/relevant_strings.txt](attachments/evidence/relevant_strings.txt).

4. **Derive the symmetric key.** The binary computes SHA-256 over the ASCII seed:

   ```text
   NotFlag{from_DrWeb_with_love}
   ```

   The resulting 32-byte key is:

   ```text
   c6d6c074e8dbf58a77f40a5180eabbaefdb5cb2c531aa5fe6bdc856304db4dee
   ```

5. **Decrypt the AES-GCM path (decoy).** Using the constant labelled `uint64_const` as the nonce, the AES-GCM ciphertext

   ```text
   311a70d1f2ec7e83c6b56b1418500409f74581657ae6399fcb0afa100a46259b484723c2d7eedd43
   ```

   with tag

   ```text
   6a73fca12d69e8852c89e95b6d35db0b
   ```

   authenticates and decrypts to:

   ```text
   NotFlag{who_the_hell_put_this_one_here?}
   ```

   This is a deliberate decoy: it is valid ciphertext under the same key, but its prefix is `NotFlag`, not the challenge wrapper.

6. **Decrypt the ChaCha20-Poly1305 path (real flag).** Using the constant labelled `int128_const` as the nonce, the ChaCha20-Poly1305 ciphertext

   ```text
   7dfef6cb99642e5e26447dd64a448224ea759af3aaf0c70e0d84387d13
   ```

   with tag

   ```text
   311699c71778094e5e33a6b00c3ff0b7
   ```

   authenticates and decrypts to:

   ```text
   DrWeb2024{T1m3_7o_G3t_5w1F7y}
   ```

7. **Verify with the standalone solver.** [attachments/solve.py](attachments/solve.py) reproduces both paths offline. It derives the SHA-256 key, verifies/decrypts both AEAD ciphertexts, reports the decoy, and prints the real flag. The source package reports this expected output:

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

- Two correctly authenticated ciphertexts can exist under the same key. The valid flag must match the mandated wrapper and be selected from the intended code path, not merely be decryptable.
- AEAD tags make it easy to verify that extracted nonce/ciphertext/tag constants are complete and correctly transcribed; both paths authenticate before plaintext is trusted.
- Apple's CryptoKit calls are visible in static Mach-O analysis, allowing offline verification without macOS.
- The seed itself looks like a flag (`NotFlag{...}`) and is used only for key derivation; treating every flag-shaped string as an answer would be a mistake.
- Preserving the exact constant names (`uint64_const`, `int128_const`) helps map disassembly operands to the solver inputs.

## Defensive Insights

- Hiding a secret in a macOS app by deriving a key from a constant seed is not secure. Static analysis reveals both the seed and the ciphertext/tag constants.
- A decoy path can mislead automated scanners that search for `Flag{`-like patterns. Validation should check the official wrapper and the surrounding control flow.
- Client-side binaries should not contain licence keys or confidential data. If local encryption is required, use Keychain-protected keys or hardware-backed storage rather than hard-coded derivation material.
- For defenders, unusual CryptoKit imports in an unsigned or ad-hoc app bundle, especially two parallel AEAD paths, are worth reviewing statically before execution. Always verify bundle signatures and notarization on real systems.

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

The original `SmallMac.zip`, the complete extracted package (including the `CTF.app` bundle, Mach-O executable, resources, and the 393 KB `disassembly_full.txt`), and the unpacked app bundle are published under [source/](source/) (password `drweb`).

## References

- [RFC 8439 — ChaCha20 and Poly1305 for IETF Protocols](https://www.rfc-editor.org/rfc/rfc8439)
- [NIST SP 800-38D — Galois/Counter Mode (GCM)](https://csrc.nist.gov/pubs/sp/800/38/d/final)
- [Apple Developer Documentation — CryptoKit](https://developer.apple.com/documentation/cryptokit)
- [PKWARE — APPNOTE.TXT (WinZip AES)](https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT)

## Original Source

- **Original package:** `SmallMac_CTF_Writeup/SmallMac_CTF_Writeup/` (source archive `SmallMac_CTF_Writeup.zip`).
- **Original language:** Persian.
- **Materials used:** the source package's `writeup.md`, `solve.py`, `extract_winzip_aes.py`, `analyze.sh`, `requirements.txt`, and selected evidence text files.
- **Editorial note:** This is a standardized English rewrite. Scripts and evidence were copied unchanged; binaries, app resources, and original archives are also published under `source/` for archival study.
