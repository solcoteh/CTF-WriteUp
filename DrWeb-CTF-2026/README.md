# Dr.Web CTF 2026 (1405 Edition)

This directory is the complete write-up and source collection for **Dr.Web CTF 2026 (1405 edition)**. Each challenge has its own `README.md` write-up, supporting materials under `assets/` and `attachments/`, and the full source material — original package, complete outer extraction, and recursively unpacked nested archives — under `source/`. For repository-wide conventions, the write-up template, and instructions for adding future CTF events, see the [repository README](../README.md).

## Event Overview

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF |
| Year | 2026 |
| Edition / Dates | 1405 edition; 7–16 December 2026 (16–25 Azar 1405) |
| Directory | `DrWeb-CTF-2026/` |
| Challenges / write-ups | 16 |
| Category | Reverse Engineering (analytical; see [Available Categories](#available-categories)) |
| Difficulty | `Not Specified` except `eBEEF3.14f` = `Medium` |
| Original source languages | Persian (14), English (1), mixed Persian/English source materials (1) |
| Source packages | 16 (15 archives + `ReallyBadChe/` folder with 14 files) |
| Event-level files | `README.md`, [`source-manifest.tsv`](source-manifest.tsv), [`Note.txt`](Note.txt) |

All 16 source packages are attributed to the **Dr.Web CTF 2026 (1405 edition)** event window; see [Provenance, Attribution, and Publication Scope](#provenance-attribution-and-publication-scope) for the basis of that attribution and the limitations.

## Event Metrics

| Metric | Value |
| --- | ---: |
| Challenge `README.md` write-ups | 16 |
| Published attachments | 198 |
| Published image assets | 4 (+ 13 `.gitkeep` placeholders) |
| Original source files under `source/original/` | 29 |
| Extracted source files under `source/extracted/` | 527 |
| Unpacked nested-archive files under `source/unpacked/` | 296 (from 28 unique archives) |
| Rows in `source-manifest.tsv` | 853 |
| Files in the 16 challenge directories | 1,083 (1,082 on disk + `part2.bin` stored as a git blob) |
| Total files in this event directory | 1,086 (challenge directories + this README + manifest + `Note.txt`) |

## Write-Up Index

Challenges are listed alphabetically. Each challenge's write-up is its own `README.md`. The **Flag / Result** column records the outcome documented in each write-up, including explicit caveats where a source did not confirm an accepted flag.

| # | Challenge | Write-Up | Primary Focus | Difficulty | Flag / Result |
| ---: | --- | --- | --- | --- | --- |
| 1 | [ABitConfused](ABitConfused/README.md) | [README.md](ABitConfused/README.md) | .NET / CLR obfuscated PE, Deflate payload, anti-analysis | Not Specified | `DrWeb{1_h34Rd_y0u_kN0w_d07net_bUT_wH47_4b0u7_51735_1n_D07ru_s36mEn7?}` |
| 2 | [Another YARA Task](AnotherYARATask/README.md) | [README.md](AnotherYARATask/README.md) | YARA rule constraint reconstruction | Not Specified | `DrWeb2024{yararararararat@drweb.ctf}` |
| 3 | [BadWebble](BadWebble/README.md) | [README.md](BadWebble/README.md) | ARM32/SWILIB firmware, 16-slot transform, container literals | Not Specified | `DrWeb2024{Why_Pr0_m4x_wh3n_CX?}` |
| 4 | [eBEEF3.14f](eBEEF3.14f/README.md) | [README.md](eBEEF3.14f/README.md) | Linux ELF with embedded eBPF tail-call chain and live map | Medium | `DrWeb{3bPf_1s_y0ur_fr3n}` |
| 5 | [EMUtreshka (Matryoshka)](EMUtreshka/README.md) | [README.md](EMUtreshka/README.md) | Multi-architecture chain: AArch64, PowerPC, SPARC, MIPS64 | Not Specified | `DrWeb{L00k_47_5p4Rc_1n_My_EyE5}` |
| 6 | [EverlastingReverse](EverlastingReverse/README.md) | [README.md](EverlastingReverse/README.md) | NRV2E-packed Godot 4.3 game, PCK AES-256-CFB, GDSC, ChaCha20 | Not Specified | `DrWeb2024{Pr4153_7h3_50uRc3_c0D3}` |
| 7 | [LeClassique](LeClassique/README.md) | [README.md](LeClassique/README.md) | Android/AndroLua APK and affine cipher | Not Specified | `DrWeb2024{5CQ7V4}` |
| 8 | [MePoem](MePoem/README.md) | [README.md](MePoem/README.md) | Shakespeare Programming Language interpretation | Not Specified | `DrWeb2024{w3b_or_n07_70_w3b_7h4t_1s_7he_qu3st10n}` |
| 9 | [Pytuition](Pytuition/README.md) | [README.md](Pytuition/README.md) | Nuitka-compiled Python constants split across two binaries | Not Specified | `DrWeb2024{l3T5_6e7_50m3_pY7h0n_d3j4VU}` |
| 10 | [Readme.txt](ReadmeTxt/README.md) | [README.md](ReadmeTxt/README.md) | RAR3 encryption, PE keygen weakness, derived PDF evidence | Not Specified | `DrWeb2024{aNy_CryPt0_SchEmE_can_bE_Br0keN_dUe_2_wEAk_keY$,1sn'T_iT?}` — see evidence caveat in write-up |
| 11 | [ReallyBadChess](ReallyBadChess/README.md) | [README.md](ReallyBadChess/README.md) | Chess move-table extraction, board-to-keyboard steganography | Not Specified | **Accepted flag unconfirmed.** Reproducible decoded text `DrwEb{R3e3@1lY_b-D_<[-]e5S!}`; earlier candidate `DrWeb{r3E3@1ly_B-d_<[-]E5s!}` |
| 12 | [RUSTirizeMe](RUSTirizeMe/README.md) | [README.md](RUSTirizeMe/README.md) | Rust PE static analysis, MD5-per-character table and permutation | Not Specified | `DrWeb{T1nyFl6}` |
| 13 | [SmallMac](SmallMac/README.md) | [README.md](SmallMac/README.md) | macOS Mach-O/CryptoKit, SHA-256 key, AES-GCM decoy, ChaCha20-Poly1305 | Not Specified | `DrWeb2024{T1m3_7o_G3t_5w1F7y}` |
| 14 | [Unbeatable](Unbeatable/README.md) | [README.md](Unbeatable/README.md) | Commodore 64 PRG, 6502 assembly, screen-code XOR | Not Specified | `DrWeb2024{k33p1n6up}` |
| 15 | [WeNeedYOU](WeNeedYOU/README.md) | [README.md](WeNeedYOU/README.md) | Android receiver chain, JNI XOR/padding transform, SQLite row walk | Not Specified | `DrWeb2024{oJ8skYbyMfE7k8TpfTYg17BcfeBNdABViTeDPGDN2vs}` |
| 16 | [WhoFramedMontyPython (Unstoppable)](WhoFramedMontyPython/README.md) | [README.md](WhoFramedMontyPython/README.md) | PyInstaller, Python 3.8 marshal, builtins hook, modular inverse | Not Specified | `DrWeb2024{17_W45_th4t_5tup1d_d1ct}` |

## Available Categories

All 16 challenges are classified as **Reverse Engineering** (analytical category); the sources generally did not preserve official category labels. The subcategories below are analytical groupings to help readers navigate by technique.

| Subcategory | Related Challenges |
| --- | --- |
| .NET / CLR and PE obfuscation | [ABitConfused](ABitConfused/README.md), [RUSTirizeMe](RUSTirizeMe/README.md), [Readme.txt](ReadmeTxt/README.md) |
| Detection engineering / rule analysis | [Another YARA Task](AnotherYARATask/README.md) |
| Embedded, firmware, and legacy architectures | [BadWebble](BadWebble/README.md), [Unbeatable](Unbeatable/README.md) |
| Multi-architecture binary chains | [EMUtreshka (Matryoshka)](EMUtreshka/README.md) |
| Linux kernel / eBPF | [eBEEF3.14f](eBEEF3.14f/README.md) |
| Game engines and script bytecode | [EverlastingReverse](EverlastingReverse/README.md) |
| Android, JNI, and Lua | [LeClassique](LeClassique/README.md), [WeNeedYOU](WeNeedYOU/README.md) |
| Esoteric languages | [MePoem](MePoem/README.md) |
| Python packaging and bytecode | [Pytuition](Pytuition/README.md), [WhoFramedMontyPython (Unstoppable)](WhoFramedMontyPython/README.md) |
| Malware-style static triage | [RUSTirizeMe](RUSTirizeMe/README.md) |
| Classical and applied cryptography | [LeClassique](LeClassique/README.md), [Readme.txt](ReadmeTxt/README.md), [SmallMac](SmallMac/README.md) |
| Steganography and visual decoding | [ReallyBadChess](ReallyBadChess/README.md) |
| macOS / Mach-O | [SmallMac](SmallMac/README.md) |
| SQLite forensics and recovery | [WeNeedYOU](WeNeedYOU/README.md) |

## Provenance, Attribution, and Publication Scope

### Event and year attribution

- All 16 source packages carry local file timestamps between **7 and 16 December 2026**, matching the Dr.Web CTF 2026 event window (16–25 Azar 1405).
- `eBEEF3.14f` source front matter explicitly records `ctf: "DrWeb CTF"` and `date: 2026-12-12`.
- `ReallyBadChess_Master_EN.md` labels the competition **Dr.Web CTF 1405 / 2026**.
- A web check confirmed that Dr.Web CTF 2026 ran **7–16 December 2026**.
- **Flag-wrapper caveat:** many challenges use the `DrWeb2024{...}` wrapper, while others use `DrWeb{...}`. `DrWeb2024` is a reused challenge flag wrapper and is **not** evidence that these write-ups belong to a 2024 event. The year in the directory name comes from the package dates and event evidence, not the flag wrapper.
- **Category and difficulty provenance:** official challenge-card category and difficulty labels were not preserved for most challenges. Categories are therefore analytical. Difficulty is `Not Specified` except for `eBEEF3.14f`, whose source front matter records `Medium`.
- **`Note.txt`:** a helper note supplied with the source packages contained only the GPG extraction command `gpg -o file.tar.gz -d file.tar.gz` and the archive password `drweb`. It is not a challenge; the original note is preserved verbatim at [`Note.txt`](Note.txt).

### Source inventory, duplicates, and publication scope

- The source location contained **16 packages**: 15 top-level archives plus the `ReallyBadChe/` folder (14 files). Extracting them produced **528 files** (527 package files plus `Note.txt`). Content hashing of that extraction identified **503 unique files**; **24 duplicate groups** accounted for **25 redundant copies**.
- **Everything from the source packages is published in this event directory:**
  - **16 English write-ups**, each at `DrWeb-CTF-2026/<Challenge>/README.md`.
  - **198 attachments** and **4 image assets** (plus 13 `.gitkeep` placeholders) under `attachments/` and `assets/`.
  - **29 original source files** under `source/original/`: 15 untouched outer archives (the raw delivered `.zip`/`.rar` packages) plus all 14 files of the original `ReallyBadChe/` folder.
  - **527 extracted files** under `source/extracted/`: the complete extraction of every outer package, including nested archives, executables, APKs, DEX/native libraries, bytecode, PDFs, databases, and raw binary dumps.
  - **296 unpacked files** under `source/unpacked/`: contents of **28 unique nested archives** (23 unique archives found across the extracted trees, plus 5 archives inside `ReallyBadChe/`), recursively unpacked with the password `drweb`. Some archives occur multiple times in the extracted trees; identical archive content is identified by SHA-256 and unpacked once. PGP-encrypted `.tar.gz` handouts were decrypted and extracted, and their decrypted plaintext `.tar.gz` is retained in the same directory. `.apk`, `.pyz`, and `.enc`/`.encrypted` payloads are preserved as files and not unpacked further.
  - [`source-manifest.tsv`](source-manifest.tsv): a 853-row manifest covering every file under `source/` plus `Note.txt`; the column schema is documented in the repository README under [Source Material and Manifest](../README.md#source-material-and-manifest).
- **Integrity and size:** files under `source/extracted/` and `source/original/` are byte-for-byte copies of the delivered/extracted material. Unpacked files were verified during extraction by archive CRC/AES authentication (ZIP), RAR/7z integrity checks, and gzip/tar checks. The manifest records sizes and SHA-256 digests for independent verification. The largest single file in this event is the untouched [`EverlastingReverse_Solution.zip`](EverlastingReverse/source/original/EverlastingReverse_Solution.zip) outer archive (52.7 MB; above GitHub's 50 MB recommendation but below the 100 MB hard limit); every file is below 100 MB.
- **Windows Defender note:** `Pytuition/source/unpacked/Pytuition_7z/part2.bin` is detected by Microsoft Defender as `Trojan:Win32/Egairtigado!rfn` and can be quarantined on checkout. The file is committed in Git as blob `130f118b9fb73cd3eccaeba97d6df15d320378a1` (6,127,616 bytes, SHA-256 `56690a393be324e4e8f13fdbe038aefcf654d55d1e6610ff3b0394ad33a30ca9`); the encrypted original `Pytuition.7z` and the complete extracted package are also published, so the binary can always be regenerated locally.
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
- **Untrusted content warning:** `source/` intentionally contains live malicious or suspicious binaries and payloads (for example `RUSTirizeMe/source/unpacked/RUSTirizeMe_rar/not_a_stealer.exe`, `ReadmeTxt/.../Crypt.exe` and `readme.txt`, `EverlastingReverse/source/unpacked/EverlastingReverse_rar/game.exe`, `eBEEF3.14f/source/unpacked/eBEEF3_14f_tar_gz/flag_guard`, `BadWebble/source/unpacked/BadWebble_tar_gz/BadWebble.elf`, `ABitConfused/source/unpacked/ABitConfused_rar/DearApplicants_10.exe`, `WeNeedYOU/source/unpacked/WeNeedYOU_zip/quiz.apk`, `LeClassique/source/unpacked/LeClassique_zip/app-release.apk`, `Unbeatable/source/unpacked/Unbeatable_zip/unbeatable.prg`, and `WhoFramedMontyPython/source/unpacked/WhoFramedMontyPython_7z/monty`), encrypted payloads, and password-protected archives. Treat everything under `source/` as untrusted evidence: do not execute any sample, do not open documents with macros or scripts enabled, and perform any dynamic analysis only in an isolated virtual machine.
- **Windows Defender:** as noted above, Defender flags `Pytuition/source/unpacked/Pytuition_7z/part2.bin` as `Trojan:Win32/Egairtigado!rfn`. If checkout reports a quarantined or missing file, verify the remaining files against `source-manifest.tsv` or re-extract `Pytuition.7z` with password `drweb`.
- **Safety:** an EMUtreshka Brainfuck block decodes to the malicious decoy `sudo rm -rf /*`. It is documented as data and must never be executed.
- **Flags:** CTF flags are published intentionally as part of the challenge solutions. They are not credentials. Do not reuse the challenge password (`drweb`) or any key material outside CTF study.
- **Links:** all links in this event README and in the challenge `README.md` files are relative paths (apart from external references in `References` sections). Each challenge `README.md` links back to this event README; repository-wide documentation is in the [repository README](../README.md). Preserved original `README.md`/`writeup.md` files inside source packages under `source/` and `ReadmeTxt/attachments/evidence/README.md` are source artifacts.
- **License / reuse:** no license file was supplied with the source packages. Treat the write-ups and scripts as study material and preserve attribution to the original sources listed in each `Original Source` section.

---

[Repository README](../README.md) · [Source manifest](source-manifest.tsv)
