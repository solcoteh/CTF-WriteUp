# CTF Write-Up Repository

A curated, standardized collection of English CTF write-ups, analysis notes, solver scripts, and supporting text evidence.

## Repository Overview

This repository contains **16 challenge write-ups** from **one CTF event**, [Dr.Web CTF 2026 (1405 edition)](DrWeb-CTF-2026/). Every challenge has an independent Markdown write-up in English, organized under `EventName-YYYY/ChallengeName/`, with supporting materials split into `assets/` and `attachments/`.

| Metric | Value |
| --- | ---: |
| Events represented | 1 |
| Challenges / write-ups | 16 |
| Published supporting files | 202 (198 attachments + 4 image assets) |
| Source packages surveyed | 16 archives |
| Source files inventoried | 528 (503 unique contents; 24 duplicate groups with 25 redundant copies) |
| Original language of sources | Persian (14), English (1), mixed Persian/English source materials (1) |
| Repository standard | Common 11-section write-up template; one root README |

All 16 source packages are attributed to the **Dr.Web CTF 2026 (1405 edition)** event window. See [Provenance, Attribution, and Exclusions](#provenance-attribution-and-exclusions) for the basis of that attribution and the limitations.

## Repository Structure

```text
.
├── README.md
└── DrWeb-CTF-2026/
    ├── ABitConfused/
    │   ├── writeup.md
    │   ├── assets/
    │   └── attachments/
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
        ├── writeup.md
        ├── assets/
        └── attachments/
```

**Naming and placement conventions**

- **Event directories:** `EventName-YYYY/`. If an event or year cannot be established, it belongs in a separately identifiable `UnknownEvent-UnknownYear/` path rather than being guessed into a known event. No challenge currently requires that fallback.
- **Challenge directories:** one directory per challenge, using a clear CamelCase slug of the challenge name (for example `ReadmeTxt` for the title "Readme.txt").
- **`writeup.md`:** the complete, standalone English write-up for that challenge. Every write-up uses the same template: `Challenge Information`, `Challenge Description`, `Technical Background`, `Analysis Overview`, `Key Findings`, `Lessons Learned`, `Defensive Insights`, `Related Files and Assets`, `References`, and `Original Source`.
- **`assets/`:** images and other media belonging to the challenge. If the source supplied none, a `.gitkeep` placeholder keeps the directory present.
- **`attachments/`:** solver scripts, reproduced evidence logs, extracted text artifacts, disassembly/analysis notes, and preserved source documents. Executable samples, encrypted archives, APKs, ELF/Mach-O/PRG/PE binaries, and raw large dumps are intentionally excluded.

## CTF Events Index

| Event | Year | Edition / Dates | Directory | Challenges | Notes |
| --- | ---: | --- | --- | ---: | --- |
| Dr.Web CTF | 2026 | 1405 edition; 7–16 December 2026 (16–25 Azar 1405) | [DrWeb-CTF-2026/](DrWeb-CTF-2026/) | 16 | All 16 source packages fall within the event window; see provenance below. |

## Write-Up Index

Challenges are listed alphabetically. The **Flag / Result** column records the outcome documented in each write-up, including explicit caveats where a source did not confirm an accepted flag.

| # | Challenge | Write-Up | Primary Focus | Difficulty | Flag / Result |
| ---: | --- | --- | --- | --- | --- |
| 1 | [ABitConfused](DrWeb-CTF-2026/ABitConfused/writeup.md) | [writeup.md](DrWeb-CTF-2026/ABitConfused/writeup.md) | .NET / CLR obfuscated PE, Deflate payload, anti-analysis | Not Specified | `DrWeb{1_h34Rd_y0u_kN0w_d07net_bUT_wH47_4b0u7_51735_1n_D07ru_s36mEn7?}` |
| 2 | [Another YARA Task](DrWeb-CTF-2026/AnotherYARATask/writeup.md) | [writeup.md](DrWeb-CTF-2026/AnotherYARATask/writeup.md) | YARA rule constraint reconstruction | Not Specified | `DrWeb2024{yararararararat@drweb.ctf}` |
| 3 | [BadWebble](DrWeb-CTF-2026/BadWebble/writeup.md) | [writeup.md](DrWeb-CTF-2026/BadWebble/writeup.md) | ARM32/SWILIB firmware, 16-slot transform, container literals | Not Specified | `DrWeb2024{Why_Pr0_m4x_wh3n_CX?}` |
| 4 | [eBEEF3.14f](DrWeb-CTF-2026/eBEEF3.14f/writeup.md) | [writeup.md](DrWeb-CTF-2026/eBEEF3.14f/writeup.md) | Linux ELF with embedded eBPF tail-call chain and live map | Medium | `DrWeb{3bPf_1s_y0ur_fr3n}` |
| 5 | [EMUtreshka (Matryoshka)](DrWeb-CTF-2026/EMUtreshka/writeup.md) | [writeup.md](DrWeb-CTF-2026/EMUtreshka/writeup.md) | Multi-architecture chain: AArch64, PowerPC, SPARC, MIPS64 | Not Specified | `DrWeb{L00k_47_5p4Rc_1n_My_EyE5}` |
| 6 | [EverlastingReverse](DrWeb-CTF-2026/EverlastingReverse/writeup.md) | [writeup.md](DrWeb-CTF-2026/EverlastingReverse/writeup.md) | NRV2E-packed Godot 4.3 game, PCK AES-256-CFB, GDSC, ChaCha20 | Not Specified | `DrWeb2024{Pr4153_7h3_50uRc3_c0D3}` |
| 7 | [LeClassique](DrWeb-CTF-2026/LeClassique/writeup.md) | [writeup.md](DrWeb-CTF-2026/LeClassique/writeup.md) | Android/AndroLua APK and affine cipher | Not Specified | `DrWeb2024{5CQ7V4}` |
| 8 | [MePoem](DrWeb-CTF-2026/MePoem/writeup.md) | [writeup.md](DrWeb-CTF-2026/MePoem/writeup.md) | Shakespeare Programming Language interpretation | Not Specified | `DrWeb2024{w3b_or_n07_70_w3b_7h4t_1s_7he_qu3st10n}` |
| 9 | [Pytuition](DrWeb-CTF-2026/Pytuition/writeup.md) | [writeup.md](DrWeb-CTF-2026/Pytuition/writeup.md) | Nuitka-compiled Python constants split across two binaries | Not Specified | `DrWeb2024{l3T5_6e7_50m3_pY7h0n_d3j4VU}` |
| 10 | [Readme.txt](DrWeb-CTF-2026/ReadmeTxt/writeup.md) | [writeup.md](DrWeb-CTF-2026/ReadmeTxt/writeup.md) | RAR3 encryption, PE keygen weakness, derived PDF evidence | Not Specified | `DrWeb2024{aNy_CryPt0_SchEmE_can_bE_Br0keN_dUe_2_wEAk_keY$,1sn'T_iT?}` — see evidence caveat in write-up |
| 11 | [ReallyBadChess](DrWeb-CTF-2026/ReallyBadChess/writeup.md) | [writeup.md](DrWeb-CTF-2026/ReallyBadChess/writeup.md) | Chess move-table extraction, board-to-keyboard steganography | Not Specified | **Accepted flag unconfirmed.** Reproducible decoded text `DrwEb{R3e3@1lY_b-D_<[-]e5S!}`; earlier candidate `DrWeb{r3E3@1ly_B-d_<[-]E5s!}` |
| 12 | [RUSTirizeMe](DrWeb-CTF-2026/RUSTirizeMe/writeup.md) | [writeup.md](DrWeb-CTF-2026/RUSTirizeMe/writeup.md) | Rust PE static analysis, MD5-per-character table and permutation | Not Specified | `DrWeb{T1nyFl6}` |
| 13 | [SmallMac](DrWeb-CTF-2026/SmallMac/writeup.md) | [writeup.md](DrWeb-CTF-2026/SmallMac/writeup.md) | macOS Mach-O/CryptoKit, SHA-256 key, AES-GCM decoy, ChaCha20-Poly1305 | Not Specified | `DrWeb2024{T1m3_7o_G3t_5w1F7y}` |
| 14 | [Unbeatable](DrWeb-CTF-2026/Unbeatable/writeup.md) | [writeup.md](DrWeb-CTF-2026/Unbeatable/writeup.md) | Commodore 64 PRG, 6502 assembly, screen-code XOR | Not Specified | `DrWeb2024{k33p1n6up}` |
| 15 | [WeNeedYOU](DrWeb-CTF-2026/WeNeedYOU/writeup.md) | [writeup.md](DrWeb-CTF-2026/WeNeedYOU/writeup.md) | Android receiver chain, JNI XOR/padding transform, SQLite row walk | Not Specified | `DrWeb2024{oJ8skYbyMfE7k8TpfTYg17BcfeBNdABViTeDPGDN2vs}` |
| 16 | [WhoFramedMontyPython (Unstoppable)](DrWeb-CTF-2026/WhoFramedMontyPython/writeup.md) | [writeup.md](DrWeb-CTF-2026/WhoFramedMontyPython/writeup.md) | PyInstaller, Python 3.8 marshal, builtins hook, modular inverse | Not Specified | `DrWeb2024{17_W45_th4t_5tup1d_d1ct}` |

## Available Categories

All 16 challenges are classified as **Reverse Engineering** (analytical category); the sources generally did not preserve official category labels. The subcategories below are analytical groupings to help readers navigate by technique.

| Subcategory | Related Challenges |
| --- | --- |
| .NET / CLR and PE obfuscation | [ABitConfused](DrWeb-CTF-2026/ABitConfused/writeup.md), [RUSTirizeMe](DrWeb-CTF-2026/RUSTirizeMe/writeup.md), [Readme.txt](DrWeb-CTF-2026/ReadmeTxt/writeup.md) |
| Detection engineering / rule analysis | [Another YARA Task](DrWeb-CTF-2026/AnotherYARATask/writeup.md) |
| Embedded, firmware, and legacy architectures | [BadWebble](DrWeb-CTF-2026/BadWebble/writeup.md), [Unbeatable](DrWeb-CTF-2026/Unbeatable/writeup.md) |
| Multi-architecture binary chains | [EMUtreshka (Matryoshka)](DrWeb-CTF-2026/EMUtreshka/writeup.md) |
| Linux kernel / eBPF | [eBEEF3.14f](DrWeb-CTF-2026/eBEEF3.14f/writeup.md) |
| Game engines and script bytecode | [EverlastingReverse](DrWeb-CTF-2026/EverlastingReverse/writeup.md) |
| Android, JNI, and Lua | [LeClassique](DrWeb-CTF-2026/LeClassique/writeup.md), [WeNeedYOU](DrWeb-CTF-2026/WeNeedYOU/writeup.md) |
| Esoteric languages | [MePoem](DrWeb-CTF-2026/MePoem/writeup.md) |
| Python packaging and bytecode | [Pytuition](DrWeb-CTF-2026/Pytuition/writeup.md), [WhoFramedMontyPython (Unstoppable)](DrWeb-CTF-2026/WhoFramedMontyPython/writeup.md) |
| Malware-style static triage | [RUSTirizeMe](DrWeb-CTF-2026/RUSTirizeMe/writeup.md) |
| Classical and applied cryptography | [LeClassique](DrWeb-CTF-2026/LeClassique/writeup.md), [Readme.txt](DrWeb-CTF-2026/ReadmeTxt/writeup.md), [SmallMac](DrWeb-CTF-2026/SmallMac/writeup.md) |
| Steganography and visual decoding | [ReallyBadChess](DrWeb-CTF-2026/ReallyBadChess/writeup.md) |
| macOS / Mach-O | [SmallMac](DrWeb-CTF-2026/SmallMac/writeup.md) |
| SQLite forensics and recovery | [WeNeedYOU](DrWeb-CTF-2026/WeNeedYOU/writeup.md) |

## Navigation Guide

1. **Start with the [Write-Up Index](#write-up-index)** to see every challenge, its focus, and its documented result.
2. **Open a `writeup.md`** for the full technical narrative. Each write-up follows the same structure so you can jump directly to `Technical Background`, `Analysis Overview`, `Key Findings`, or `Defensive Insights`.
3. **Use the "Related Files and Assets" table** at the end of each write-up to reach its solver scripts, evidence logs, disassembly notes, and images via relative links.
4. **Check the "Original Source" section** in a write-up for provenance, original language, and what was excluded from publication.
5. **Browse the [CTF Events Index](#ctf-events-index)** to see the event-level directory layout.
6. **Use the [Available Categories](#available-categories)** table if you want to study a specific technique rather than a specific challenge.
7. **For the direct links only**, use [Direct Links to Write-Ups](#direct-links-to-write-ups) below.

## Direct Links to Write-Ups

- [ABitConfused — writeup.md](DrWeb-CTF-2026/ABitConfused/writeup.md)
- [Another YARA Task — writeup.md](DrWeb-CTF-2026/AnotherYARATask/writeup.md)
- [BadWebble — writeup.md](DrWeb-CTF-2026/BadWebble/writeup.md)
- [eBEEF3.14f — writeup.md](DrWeb-CTF-2026/eBEEF3.14f/writeup.md)
- [EMUtreshka (Matryoshka) — writeup.md](DrWeb-CTF-2026/EMUtreshka/writeup.md)
- [EverlastingReverse — writeup.md](DrWeb-CTF-2026/EverlastingReverse/writeup.md)
- [LeClassique — writeup.md](DrWeb-CTF-2026/LeClassique/writeup.md)
- [MePoem — writeup.md](DrWeb-CTF-2026/MePoem/writeup.md)
- [Pytuition — writeup.md](DrWeb-CTF-2026/Pytuition/writeup.md)
- [Readme.txt — writeup.md](DrWeb-CTF-2026/ReadmeTxt/writeup.md)
- [ReallyBadChess — writeup.md](DrWeb-CTF-2026/ReallyBadChess/writeup.md)
- [RUSTirizeMe — writeup.md](DrWeb-CTF-2026/RUSTirizeMe/writeup.md)
- [SmallMac — writeup.md](DrWeb-CTF-2026/SmallMac/writeup.md)
- [Unbeatable — writeup.md](DrWeb-CTF-2026/Unbeatable/writeup.md)
- [WeNeedYOU — writeup.md](DrWeb-CTF-2026/WeNeedYOU/writeup.md)
- [WhoFramedMontyPython (Unstoppable) — writeup.md](DrWeb-CTF-2026/WhoFramedMontyPython/writeup.md)

## Provenance, Attribution, and Exclusions

### Event and year attribution

- All 16 source packages carry local file timestamps between **7 and 16 December 2026**, matching the Dr.Web CTF 2026 event window (16–25 Azar 1405).
- `eBEEF3.14f` source front matter explicitly records `ctf: "DrWeb CTF"` and `date: 2026-12-12`.
- `ReallyBadChess_Master_EN.md` labels the competition **Dr.Web CTF 1405 / 2026**.
- A web check confirmed that Dr.Web CTF 2026 ran **7–16 December 2026**.
- **Flag-wrapper caveat:** many challenges use the `DrWeb2024{...}` wrapper, while others use `DrWeb{...}`. `DrWeb2024` is a reused challenge flag wrapper and is **not** evidence that these write-ups belong to a 2024 event. The year in the directory name comes from the package dates and event evidence, not the flag wrapper.
- **Category and difficulty provenance:** official challenge-card category and difficulty labels were not preserved for most challenges. Categories are therefore analytical. Difficulty is `Not Specified` except for `eBEEF3.14f`, whose source front matter records `Medium`.
- **`Note.txt`:** a helper note in the source archive contained only the GPG extraction command `gpg -o file.tar.gz -d file.tar.gz` and the archive password `drweb`. It is not a challenge and is not published as a write-up.

### Source inventory, duplicates, and publication scope

- The untouched local source archive contained **528 files** across 16 archived write-up/challenge packages (extracted for analysis only). Content hashing identified **503 unique files**; **24 duplicate groups** accounted for **25 redundant copies**. Duplicates were registered rather than republished repeatedly.
- The repository publishes the **16 rewritten English write-ups**, **198 attachment files**, **4 image assets**, and 13 `.gitkeep` placeholders. One additional preserved English analysis document (`ReallyBadChess_Writeup_EN.md`) is included alongside the master investigation and is counted in the 198 attachments.
- **Intentionally not republished:**
  - original password-protected or encrypted challenge archives (`.zip`, `.7z`, `.rar`, GPG-wrapped `.tar.gz` and `.tar.gz` handouts);
  - executable binaries and bytecode: PE/ELF/Mach-O, APKs, DEX, native `.so` libraries, eBPF objects, C64 `.prg`, Python/PyInstaller marshals, `.gdc`, PDFs, databases, and raw encrypted payloads;
  - suspicious samples such as `not_a_stealer.exe` (deliberately absent from its source package as well);
  - large full dumps, full recovered project trees, and intermediate binary artifacts.
- The originals remain unchanged in the source location; no original files were modified or deleted.
- A text-oriented secret/PII scan was run over the published files. The only matches were benign: a local git owner name in the work clone's `.git/config` (not published), a public CTF contact address, OpenSSL public strings, and regex false positives in scripts and a PNG. No credentials or private keys were found in the published text.

### Unresolved or limited findings retained in the write-ups

- **ReallyBadChess:** the 28-byte decoded text is reproducible, but no accepted competition flag is confirmed in the available evidence; two candidate forms are documented as unresolved.
- **Readme.txt:** the RAR3 extraction, filename decode, and key-generation weakness are reproduced, but the exact `time()` seed/private scalar was not recovered and byte-exact decryption from the 719,270-byte payload to the 733,191-byte readable PDF is not proven. The PDF is a derived artifact supplied in the investigation; the flag is reported from that artifact with the caveat recorded in the write-up.
- **LeClassique:** `assets/import.lua` is neither plaintext Lua nor standard bytecode, and the original XXTEA hypothesis could not be reproduced; that hypothesis is not asserted. The affine cipher and flag fragments are recovered from the preserved evidence.
- **Another YARA Task:** the rule is uncompiled, contains unusual constructs, and no 505-byte matching carrier file was preserved. The flag is reconstructed from the rule's intended constraints and was not validated with a YARA runtime.
- **MePoem:** the reference runner requires an external `spl2c`/`libspl` toolchain that is not bundled; the flag is reproduced through static interpretation and preserved output.
- **Pytuition / Readme.txt / Unbeatable:** some helper scripts expect locally extracted binaries or an external `7z`/`libarchive` dependency. Those binaries are not in this repository.

## Verification, Safety, and Usage Notes

- **Static analysis only:** no unknown executable, APK, ELF, Mach-O, C64 program, or challenge archive was executed on the host. Targeted verification scripts were run only against preserved text/algorithm reconstructions.
- **Safety:** an EMUtreshka Brainfuck block decodes to the malicious decoy `sudo rm -rf /*`. It is documented as data and must never be executed.
- **Flags:** CTF flags are published intentionally as part of the challenge solutions. They are not credentials. Do not reuse any challenge password (`drweb`) or key material outside CTF study.
- **Links:** all links in this README and in the write-ups are relative repository paths (apart from external references in `References` sections). The root README is the only general repository README; `ReadmeTxt/attachments/evidence/README.md` is a preserved original evidence index included as a source artifact.
- **License / reuse:** no license file was supplied with the source packages. Treat the write-ups and scripts as study material and preserve attribution to the original sources listed in each `Original Source` section.
