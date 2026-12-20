# CTF Write-Up Repository

A complete, standardized collection of English CTF write-ups, analysis notes, solver scripts, supporting evidence, and the full original challenge packages.

## Repository Overview

This repository contains **16 challenge write-ups** from **one CTF event**, [Dr.Web CTF 2026 (1405 edition)](DrWeb-CTF-2026/). Every challenge has an independent Markdown write-up in English at `EventName-YYYY/ChallengeName/README.md`, supporting materials under `assets/` and `attachments/`, and the complete source material — the original package as delivered, its full outer extraction, and recursively unpacked nested archives — under `source/`.

| Metric | Value |
| --- | ---: |
| Events represented | 1 |
| Challenges / write-ups | 16 |
| Challenge `README.md` files | 16 (one per challenge) |
| Published attachments | 198 |
| Published image assets | 4 (+ 13 `.gitkeep` placeholders) |
| Original source packages | 16 (15 archives + `ReallyBadChe/` folder with 14 files) |
| Original source files under `source/original/` | 29 |
| Extracted source files under `source/extracted/` | 527 |
| Unpacked nested-archive files under `source/unpacked/` | 296 (from 28 unique archives) |
| Files in `source-manifest.tsv` | 853 |
| Total files in repository | 1,086 |
| Original language of sources | Persian (14), English (1), mixed Persian/English source materials (1) |
| Repository standard | Common 11-section write-up template; one `README.md` per challenge; complete source archive under `source/` |

All 16 source packages are attributed to the **Dr.Web CTF 2026 (1405 edition)** event window. See [Provenance, Attribution, and Publication Scope](#provenance-attribution-and-publication-scope) for the basis of that attribution and the limitations.

## Repository Structure

```text
.
├── README.md
└── DrWeb-CTF-2026/
    ├── Note.txt
    ├── source-manifest.tsv
    ├── ABitConfused/
    │   ├── README.md
    │   ├── assets/
    │   ├── attachments/
    │   └── source/
    │       ├── original/
    │       ├── extracted/
    │       └── unpacked/
    ├── AnotherYARATask/
    ├── BadWebble/
    ├── eBEEF3.14f/
    ├── EMUtreshka/
    ├── EverlastingReverse/
    ├── LeClassique/
    ├── MePoem/
    ├── Pytuition/
    ├── ReadmeTxt/
    ├── ReallyBadChess/
    ├── RUSTirizeMe/
    ├── SmallMac/
    ├── Unbeatable/
    ├── WeNeedYOU/
    └── WhoFramedMontyPython/
        ├── README.md
        ├── assets/
        ├── attachments/
        └── source/
            ├── original/
            ├── extracted/
            └── unpacked/
```

**Naming and placement conventions**

- **Event directories:** `EventName-YYYY/`. If an event or year cannot be established, it belongs in a separately identifiable `UnknownEvent-UnknownYear/` path rather than being guessed into a known event. No challenge currently requires that fallback.
- **Challenge directories:** one directory per challenge, using a clear CamelCase slug of the challenge name (for example `ReadmeTxt` for the title "Readme.txt").
- **`README.md`:** the complete, standalone English write-up for that challenge — one `README.md` per challenge directory. Every write-up uses the same template: `Challenge Information`, `Challenge Description`, `Technical Background`, `Analysis Overview`, `Key Findings`, `Lessons Learned`, `Defensive Insights`, `Related Files and Assets`, `References`, and `Original Source`. Source packages under `source/` also contain their own original `README.md`/`writeup.md` files, preserved exactly as delivered; those are archival source artifacts, not the challenge write-ups.
- **`assets/`:** images and other media belonging to the challenge. If the source supplied none, a `.gitkeep` placeholder keeps the directory present.
- **`attachments/`:** selected solver scripts, reproduced evidence logs, extracted text artifacts, disassembly/analysis notes, and preserved source documents. The complete original material is published under `source/`.
- **`source/original/`:** the source package exactly as delivered — the untouched outer archive, or for ReallyBadChess the original `ReallyBadChe/` folder with its 14 files.
- **`source/extracted/`:** the complete extraction of the outer source package, including nested archives, executables, APKs, bytecode, PDFs, databases, and raw evidence exactly as delivered.
- **`source/unpacked/`:** recursively unpacked contents of nested archives (password `drweb`), one directory per unique archive content deduplicated by SHA-256. PGP-encrypted `.tar.gz` handouts were decrypted and extracted, and the decrypted plaintext `.tar.gz` is retained alongside its members. `.apk`, `.pyz`, and `.enc`/`.encrypted` payloads are preserved as files without further unpacking.
- **`source-manifest.tsv`:** machine-readable inventory of every file under `source/` (853 rows), with section, challenge, repository path, origin, extraction method, byte size, and SHA-256 hash.
- **`Note.txt`:** the original helper note supplied with the source packages (the GPG extraction command and the archive password `drweb`), preserved verbatim at [`DrWeb-CTF-2026/Note.txt`](DrWeb-CTF-2026/Note.txt).

## CTF Events Index

| Event | Year | Edition / Dates | Directory | Challenges | Notes |
| --- | ---: | --- | --- | ---: | --- |
| Dr.Web CTF | 2026 | 1405 edition; 7–16 December 2026 (16–25 Azar 1405) | [DrWeb-CTF-2026/](DrWeb-CTF-2026/) | 16 | All 16 source packages fall within the event window; see provenance below. |

## Write-Up Index

Challenges are listed alphabetically. Each challenge's write-up is its own `README.md`. The **Flag / Result** column records the outcome documented in each write-up, including explicit caveats where a source did not confirm an accepted flag.

| # | Challenge | Write-Up | Primary Focus | Difficulty | Flag / Result |
| ---: | --- | --- | --- | --- | --- |
| 1 | [ABitConfused](DrWeb-CTF-2026/ABitConfused/README.md) | [README.md](DrWeb-CTF-2026/ABitConfused/README.md) | .NET / CLR obfuscated PE, Deflate payload, anti-analysis | Not Specified | `DrWeb{1_h34Rd_y0u_kN0w_d07net_bUT_wH47_4b0u7_51735_1n_D07ru_s36mEn7?}` |
| 2 | [Another YARA Task](DrWeb-CTF-2026/AnotherYARATask/README.md) | [README.md](DrWeb-CTF-2026/AnotherYARATask/README.md) | YARA rule constraint reconstruction | Not Specified | `DrWeb2024{yararararararat@drweb.ctf}` |
| 3 | [BadWebble](DrWeb-CTF-2026/BadWebble/README.md) | [README.md](DrWeb-CTF-2026/BadWebble/README.md) | ARM32/SWILIB firmware, 16-slot transform, container literals | Not Specified | `DrWeb2024{Why_Pr0_m4x_wh3n_CX?}` |
| 4 | [eBEEF3.14f](DrWeb-CTF-2026/eBEEF3.14f/README.md) | [README.md](DrWeb-CTF-2026/eBEEF3.14f/README.md) | Linux ELF with embedded eBPF tail-call chain and live map | Medium | `DrWeb{3bPf_1s_y0ur_fr3n}` |
| 5 | [EMUtreshka (Matryoshka)](DrWeb-CTF-2026/EMUtreshka/README.md) | [README.md](DrWeb-CTF-2026/EMUtreshka/README.md) | Multi-architecture chain: AArch64, PowerPC, SPARC, MIPS64 | Not Specified | `DrWeb{L00k_47_5p4Rc_1n_My_EyE5}` |
| 6 | [EverlastingReverse](DrWeb-CTF-2026/EverlastingReverse/README.md) | [README.md](DrWeb-CTF-2026/EverlastingReverse/README.md) | NRV2E-packed Godot 4.3 game, PCK AES-256-CFB, GDSC, ChaCha20 | Not Specified | `DrWeb2024{Pr4153_7h3_50uRc3_c0D3}` |
| 7 | [LeClassique](DrWeb-CTF-2026/LeClassique/README.md) | [README.md](DrWeb-CTF-2026/LeClassique/README.md) | Android/AndroLua APK and affine cipher | Not Specified | `DrWeb2024{5CQ7V4}` |
| 8 | [MePoem](DrWeb-CTF-2026/MePoem/README.md) | [README.md](DrWeb-CTF-2026/MePoem/README.md) | Shakespeare Programming Language interpretation | Not Specified | `DrWeb2024{w3b_or_n07_70_w3b_7h4t_1s_7he_qu3st10n}` |
| 9 | [Pytuition](DrWeb-CTF-2026/Pytuition/README.md) | [README.md](DrWeb-CTF-2026/Pytuition/README.md) | Nuitka-compiled Python constants split across two binaries | Not Specified | `DrWeb2024{l3T5_6e7_50m3_pY7h0n_d3j4VU}` |
| 10 | [Readme.txt](DrWeb-CTF-2026/ReadmeTxt/README.md) | [README.md](DrWeb-CTF-2026/ReadmeTxt/README.md) | RAR3 encryption, PE keygen weakness, derived PDF evidence | Not Specified | `DrWeb2024{aNy_CryPt0_SchEmE_can_bE_Br0keN_dUe_2_wEAk_keY$,1sn'T_iT?}` — see evidence caveat in write-up |
| 11 | [ReallyBadChess](DrWeb-CTF-2026/ReallyBadChess/README.md) | [README.md](DrWeb-CTF-2026/ReallyBadChess/README.md) | Chess move-table extraction, board-to-keyboard steganography | Not Specified | **Accepted flag unconfirmed.** Reproducible decoded text `DrwEb{R3e3@1lY_b-D_<[-]e5S!}`; earlier candidate `DrWeb{r3E3@1ly_B-d_<[-]E5s!}` |
| 12 | [RUSTirizeMe](DrWeb-CTF-2026/RUSTirizeMe/README.md) | [README.md](DrWeb-CTF-2026/RUSTirizeMe/README.md) | Rust PE static analysis, MD5-per-character table and permutation | Not Specified | `DrWeb{T1nyFl6}` |
| 13 | [SmallMac](DrWeb-CTF-2026/SmallMac/README.md) | [README.md](DrWeb-CTF-2026/SmallMac/README.md) | macOS Mach-O/CryptoKit, SHA-256 key, AES-GCM decoy, ChaCha20-Poly1305 | Not Specified | `DrWeb2024{T1m3_7o_G3t_5w1F7y}` |
| 14 | [Unbeatable](DrWeb-CTF-2026/Unbeatable/README.md) | [README.md](DrWeb-CTF-2026/Unbeatable/README.md) | Commodore 64 PRG, 6502 assembly, screen-code XOR | Not Specified | `DrWeb2024{k33p1n6up}` |
| 15 | [WeNeedYOU](DrWeb-CTF-2026/WeNeedYOU/README.md) | [README.md](DrWeb-CTF-2026/WeNeedYOU/README.md) | Android receiver chain, JNI XOR/padding transform, SQLite row walk | Not Specified | `DrWeb2024{oJ8skYbyMfE7k8TpfTYg17BcfeBNdABViTeDPGDN2vs}` |
| 16 | [WhoFramedMontyPython (Unstoppable)](DrWeb-CTF-2026/WhoFramedMontyPython/README.md) | [README.md](DrWeb-CTF-2026/WhoFramedMontyPython/README.md) | PyInstaller, Python 3.8 marshal, builtins hook, modular inverse | Not Specified | `DrWeb2024{17_W45_th4t_5tup1d_d1ct}` |

## Available Categories

All 16 challenges are classified as **Reverse Engineering** (analytical category); the sources generally did not preserve official category labels. The subcategories below are analytical groupings to help readers navigate by technique.

| Subcategory | Related Challenges |
| --- | --- |
| .NET / CLR and PE obfuscation | [ABitConfused](DrWeb-CTF-2026/ABitConfused/README.md), [RUSTirizeMe](DrWeb-CTF-2026/RUSTirizeMe/README.md), [Readme.txt](DrWeb-CTF-2026/ReadmeTxt/README.md) |
| Detection engineering / rule analysis | [Another YARA Task](DrWeb-CTF-2026/AnotherYARATask/README.md) |
| Embedded, firmware, and legacy architectures | [BadWebble](DrWeb-CTF-2026/BadWebble/README.md), [Unbeatable](DrWeb-CTF-2026/Unbeatable/README.md) |
| Multi-architecture binary chains | [EMUtreshka (Matryoshka)](DrWeb-CTF-2026/EMUtreshka/README.md) |
| Linux kernel / eBPF | [eBEEF3.14f](DrWeb-CTF-2026/eBEEF3.14f/README.md) |
| Game engines and script bytecode | [EverlastingReverse](DrWeb-CTF-2026/EverlastingReverse/README.md) |
| Android, JNI, and Lua | [LeClassique](DrWeb-CTF-2026/LeClassique/README.md), [WeNeedYOU](DrWeb-CTF-2026/WeNeedYOU/README.md) |
| Esoteric languages | [MePoem](DrWeb-CTF-2026/MePoem/README.md) |
| Python packaging and bytecode | [Pytuition](DrWeb-CTF-2026/Pytuition/README.md), [WhoFramedMontyPython (Unstoppable)](DrWeb-CTF-2026/WhoFramedMontyPython/README.md) |
| Malware-style static triage | [RUSTirizeMe](DrWeb-CTF-2026/RUSTirizeMe/README.md) |
| Classical and applied cryptography | [LeClassique](DrWeb-CTF-2026/LeClassique/README.md), [Readme.txt](DrWeb-CTF-2026/ReadmeTxt/README.md), [SmallMac](DrWeb-CTF-2026/SmallMac/README.md) |
| Steganography and visual decoding | [ReallyBadChess](DrWeb-CTF-2026/ReallyBadChess/README.md) |
| macOS / Mach-O | [SmallMac](DrWeb-CTF-2026/SmallMac/README.md) |
| SQLite forensics and recovery | [WeNeedYOU](DrWeb-CTF-2026/WeNeedYOU/README.md) |

## Navigation Guide

1. **Start with the [Write-Up Index](#write-up-index)** to see every challenge, its focus, and its documented result.
2. **Open a challenge's `README.md`** for the full technical narrative. Each write-up follows the same structure so you can jump directly to `Technical Background`, `Analysis Overview`, `Key Findings`, or `Defensive Insights`.
3. **Use the "Related Files and Assets" table** at the end of each write-up to reach its solver scripts, evidence logs, disassembly notes, images, and `source/` directory via relative links.
4. **Browse `source/` and [`source-manifest.tsv`](DrWeb-CTF-2026/source-manifest.tsv)** for the original packages, complete extracted source trees, and recursively unpacked nested archives. The "Original Source" section of each write-up records provenance, original language, and the source material now published under `source/`.
5. **Browse the [CTF Events Index](#ctf-events-index)** to see the event-level directory layout.
6. **Use the [Available Categories](#available-categories)** table if you want to study a specific technique rather than a specific challenge.
7. **For the direct links only**, use [Direct Links to Write-Ups](#direct-links-to-write-ups) below.

## Direct Links to Write-Ups

- [ABitConfused — README.md](DrWeb-CTF-2026/ABitConfused/README.md)
- [Another YARA Task — README.md](DrWeb-CTF-2026/AnotherYARATask/README.md)
- [BadWebble — README.md](DrWeb-CTF-2026/BadWebble/README.md)
- [eBEEF3.14f — README.md](DrWeb-CTF-2026/eBEEF3.14f/README.md)
- [EMUtreshka (Matryoshka) — README.md](DrWeb-CTF-2026/EMUtreshka/README.md)
- [EverlastingReverse — README.md](DrWeb-CTF-2026/EverlastingReverse/README.md)
- [LeClassique — README.md](DrWeb-CTF-2026/LeClassique/README.md)
- [MePoem — README.md](DrWeb-CTF-2026/MePoem/README.md)
- [Pytuition — README.md](DrWeb-CTF-2026/Pytuition/README.md)
- [Readme.txt — README.md](DrWeb-CTF-2026/ReadmeTxt/README.md)
- [ReallyBadChess — README.md](DrWeb-CTF-2026/ReallyBadChess/README.md)
- [RUSTirizeMe — README.md](DrWeb-CTF-2026/RUSTirizeMe/README.md)
- [SmallMac — README.md](DrWeb-CTF-2026/SmallMac/README.md)
- [Unbeatable — README.md](DrWeb-CTF-2026/Unbeatable/README.md)
- [WeNeedYOU — README.md](DrWeb-CTF-2026/WeNeedYOU/README.md)
- [WhoFramedMontyPython (Unstoppable) — README.md](DrWeb-CTF-2026/WhoFramedMontyPython/README.md)

## Provenance, Attribution, and Publication Scope

### Event and year attribution

- All 16 source packages carry local file timestamps between **7 and 16 December 2026**, matching the Dr.Web CTF 2026 event window (16–25 Azar 1405).
- `eBEEF3.14f` source front matter explicitly records `ctf: "DrWeb CTF"` and `date: 2026-12-12`.
- `ReallyBadChess_Master_EN.md` labels the competition **Dr.Web CTF 1405 / 2026**.
- A web check confirmed that Dr.Web CTF 2026 ran **7–16 December 2026**.
- **Flag-wrapper caveat:** many challenges use the `DrWeb2024{...}` wrapper, while others use `DrWeb{...}`. `DrWeb2024` is a reused challenge flag wrapper and is **not** evidence that these write-ups belong to a 2024 event. The year in the directory name comes from the package dates and event evidence, not the flag wrapper.
- **Category and difficulty provenance:** official challenge-card category and difficulty labels were not preserved for most challenges. Categories are therefore analytical. Difficulty is `Not Specified` except for `eBEEF3.14f`, whose source front matter records `Medium`.
- **`Note.txt`:** a helper note supplied with the source packages contained only the GPG extraction command `gpg -o file.tar.gz -d file.tar.gz` and the archive password `drweb`. It is not a challenge; the original note is preserved verbatim at [`DrWeb-CTF-2026/Note.txt`](DrWeb-CTF-2026/Note.txt).

### Source inventory, duplicates, and publication scope

- The source location contained **16 packages**: 15 top-level archives plus the `ReallyBadChe/` folder (14 files). Extracting them produced **528 files** (527 package files plus `Note.txt`). Content hashing of that extraction identified **503 unique files**; **24 duplicate groups** accounted for **25 redundant copies**.
- **Everything is published in this repository:**
  - **16 English write-ups**, each at `DrWeb-CTF-2026/<Challenge>/README.md`.
  - **198 attachments** and **4 image assets** (plus 13 `.gitkeep` placeholders) under `attachments/` and `assets/`.
  - **29 original source files** under `source/original/`: 15 untouched outer archives (the raw delivered `.zip`/`.rar` packages) plus all 14 files of the original `ReallyBadChe/` folder.
  - **527 extracted files** under `source/extracted/`: the complete extraction of every outer package, including nested archives, executables, APKs, DEX/native libraries, bytecode, PDFs, databases, and raw binary dumps.
  - **296 unpacked files** under `source/unpacked/`: contents of **28 unique nested archives** (23 unique archives found across the extracted trees, plus 5 archives inside `ReallyBadChe/`), recursively unpacked with the password `drweb`. Some archives occur multiple times in the extracted trees; identical archive content is identified by SHA-256 and unpacked once. PGP-encrypted `.tar.gz` handouts were decrypted and extracted, and their decrypted plaintext `.tar.gz` is retained in the same directory. `.apk`, `.pyz`, and `.enc`/`.encrypted` payloads are preserved as files and not unpacked further.
  - [`DrWeb-CTF-2026/source-manifest.tsv`](DrWeb-CTF-2026/source-manifest.tsv): a 853-row manifest covering every file under `source/`.
- **Manifest schema:** `source-manifest.tsv` has seven tab-separated columns:

  | Column | Meaning |
  | --- | --- |
  | `section` | `original`, `extracted`, `unpacked`, or `note` |
  | `challenge` | Challenge directory name (empty for `Note.txt`) |
  | `repository_path` | Path relative to the repository root |
  | `origin` | Source archive, source folder file, or extraction origin |
  | `detail` | Provenance note or extraction method (RAR/7z/ZIP/WinZip-AES/PGP/tar.gz/gzip, password `drweb`) |
  | `bytes` | File size in bytes |
  | `sha256` | SHA-256 digest of the file |

- **Integrity and size:** files under `source/extracted/` and `source/original/` are byte-for-byte copies of the delivered/extracted material. Unpacked files were verified during extraction by archive CRC/AES authentication (ZIP), RAR/7z integrity checks, and gzip/tar checks. The manifest records sizes and SHA-256 digests for independent verification. The largest single file is the untouched `EverlastingReverse_Solution.zip` outer archive (52.7 MB); every file is below GitHub's 100 MB limit.
- **Windows Defender note:** `DrWeb-CTF-2026/Pytuition/source/unpacked/Pytuition_7z/part2.bin` is detected by Microsoft Defender as `Trojan:Win32/Egairtigado!rfn` and can be quarantined on checkout. The file is committed in Git as blob `130f118b9fb73cd3eccaeba97d6df15d320378a1` (6,127,616 bytes, SHA-256 `56690a393be324e4e8f13fdbe038aefcf654d55d1e6610ff3b0394ad33a30ca9`); the encrypted original `Pytuition.7z` and the complete extracted package are also published, so the binary can always be regenerated locally.
- The originals in the source location remain unchanged; no original files were modified or deleted.
- **Preserved metadata in source artifacts:** files under `source/` are published exactly as delivered and are not sanitized. Some original artifacts therefore retain their source metadata, such as the source author's handle in the eBEEF3.14f front matter and original local Windows workspace paths in the ReallyBadChess investigation notes.
- **Credential-like strings:** the only credential-like strings found in the challenge material are the intentional challenge password (`drweb`), CTF flags, and public CTF contact addresses. No private keys or personal credentials were identified.

### Unresolved or limited findings retained in the write-ups

- **ReallyBadChess:** the 28-byte decoded text is reproducible, but no accepted competition flag is confirmed in the available evidence; two candidate forms are documented as unresolved.
- **Readme.txt:** the RAR3 extraction, filename decode, and key-generation weakness are reproduced, but the exact `time()` seed/private scalar was not recovered and byte-exact decryption from the 719,270-byte payload to the 733,191-byte readable PDF is not proven. The PDF is a derived artifact supplied in the investigation; the flag is reported from that artifact with the caveat recorded in the write-up.
- **LeClassique:** `assets/import.lua` is neither plaintext Lua nor standard bytecode, and the original XXTEA hypothesis could not be reproduced; that hypothesis is not asserted. The affine cipher and flag fragments are recovered from the preserved evidence.
- **Another YARA Task:** the rule is uncompiled, contains unusual constructs, and no 505-byte matching carrier file was preserved. The flag is reconstructed from the rule's intended constraints and was not validated with a YARA runtime.
- **MePoem:** the reference runner requires an external `spl2c`/`libspl` toolchain that is not bundled; the flag is reproduced through static interpretation and preserved output.
- **Pytuition / Readme.txt / Unbeatable:** some helper scripts expect locally extracted binaries or an external `7z`/`libarchive` dependency. All original archives and extracted binaries are now published under `source/`; if a helper script expects its original working layout, extract the corresponding archive with password `drweb`.

## Verification, Safety, and Usage Notes

- **Static analysis only:** no unknown executable, APK, ELF, Mach-O, C64 program, or challenge archive was executed on the host. Archives were only listed, decrypted, and unpacked; targeted verification scripts were run only against preserved text/algorithm reconstructions and extracted data.
- **Untrusted content warning:** `source/` intentionally contains live malicious or suspicious binaries and payloads (for example `not_a_stealer.exe`, `Crypt.exe`, `readme.txt`, `game.exe`, `flag_guard`, `BadWebble.elf`, `DearApplicants_10.exe`, `quiz.apk`, `app-release.apk`, `unbeatable.prg`, and `monty`), encrypted payloads, and password-protected archives. Treat everything under `source/` as untrusted evidence: do not execute any sample, do not open documents with macros or scripts enabled, and perform any dynamic analysis only in an isolated virtual machine. CTF flags and the challenge password `drweb` are published intentionally for archival study; they are not credentials and must not be reused outside CTF study.
- **Windows Defender:** as noted above, Defender flags `Pytuition/source/unpacked/Pytuition_7z/part2.bin` as `Trojan:Win32/Egairtigado!rfn`. If checkout reports a quarantined or missing file, verify the remaining files against `source-manifest.tsv` or re-extract `Pytuition.7z` with password `drweb`.
- **Safety:** an EMUtreshka Brainfuck block decodes to the malicious decoy `sudo rm -rf /*`. It is documented as data and must never be executed.
- **Flags:** CTF flags are published intentionally as part of the challenge solutions. They are not credentials. Do not reuse any challenge password (`drweb`) or key material outside CTF study.
- **Links:** all links in this README and in the challenge `README.md` files are relative repository paths (apart from external references in `References` sections). The root README is the only general repository README; each challenge has its own `README.md`; `ReadmeTxt/attachments/evidence/README.md` and the `README.md`/`writeup.md` files inside source packages under `source/` are preserved original source artifacts.
- **License / reuse:** no license file was supplied with the source packages. Treat the write-ups and scripts as study material and preserve attribution to the original sources listed in each `Original Source` section.
