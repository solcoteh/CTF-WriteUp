# Dr.Web CTF 2026 (1405 Edition)

This folder is the complete write-up and source collection for **Dr.Web CTF 2026 (1405 edition)**. Each challenge has its own `README.md` write-up, support files under `assets/` and `attachments/`, and the full published source material under `source/`: the original package, the complete outer extraction, and the nested archives unpacked again.

For repository-wide rules, the documentation standards, and how to add a new CTF event, see the [repository README](../README.md).

## Event Overview

**Dr.Web CTF 2026** was the 1405 edition of the Dr.Web CTF. It ran from **7 to 16 December 2026 (16-25 Azar 1405)**. This event folder has 16 standalone English challenge write-ups, their support files, and the complete source material for every challenge.

All 16 challenges are grouped analytically as **Reverse Engineering**. They cover .NET/CLR and PE obfuscation, embedded firmware and old architectures, Linux eBPF, game-engine bytecode, Android/JNI/Lua, macOS Mach-O, esoteric languages, Python packaging, malware-style static triage, classical and applied cryptography, steganography, and SQLite recovery. Official challenge-card category and difficulty labels were not kept for most challenges. [Event Information](#event-information) and [Challenge Categories](#challenge-categories) record the evidence, the method, and the limitations.

Use the [Write-Up Index](#write-up-index) to open a challenge's `README.md`. Use [Challenge Status](#challenge-status) to check caveats and open issues before citing a result.

## Event Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF |
| Year | 2026 |
| Edition / Dates | 1405 edition; 7-16 December 2026 (16-25 Azar 1405) |
| Directory | `DrWeb-CTF-2026/` |
| Challenges / Write-Ups | 16 |
| Category | Reverse Engineering (analytical; see [Challenge Categories](#challenge-categories)) |
| Difficulty | `Not Specified` except `eBEEF3.14f` = `Medium` |
| Original source languages | Persian (14), English (1), mixed Persian/English source materials (1) |
| Source packages | 16 (15 top-level archives + `ReallyBadChe/` folder with 14 files) |
| Event-level files | [`README.md`](README.md), [`source-manifest.tsv`](source-manifest.tsv), [`Note.txt`](Note.txt) |

### Attribution and Provenance

- All 16 source packages have local file timestamps between **7 and 16 December 2026**. This matches the Dr.Web CTF 2026 event window (16-25 Azar 1405).
- The `eBEEF3.14f` source front matter records `ctf: "DrWeb CTF"`, `date: 2026-12-12`, `category: reverse`, and `difficulty: medium`.
- `ReallyBadChess_Master_EN.md` calls the competition **Dr.Web CTF 1405 / 2026**.
- A web check confirmed that Dr.Web CTF 2026 ran **7-16 December 2026**.
- **Flag-wrapper caveat:** many challenges use the `DrWeb2024{...}` wrapper, and others use `DrWeb{...}`. `DrWeb2024` is a reused challenge flag wrapper. It is **not** evidence that these write-ups belong to a 2024 event. The year in the folder name comes from the package dates and event evidence, not from the flag wrapper.
- **Category and difficulty provenance:** official labels were not kept for most challenges. Categories are therefore analytical. Difficulty is `Not Specified` except for `eBEEF3.14f`, whose source front matter says `Medium`.
- **`Note.txt`:** this helper note came with the source packages. It only contains the GPG extraction command `gpg -o file.tar.gz -d file.tar.gz` and the archive password `drweb`. It is not a challenge. The original note is kept unchanged at [`Note.txt`](Note.txt).

### Source Inventory and Publication Scope

- The source location had **16 packages**: 15 top-level archives plus the `ReallyBadChe/` folder (14 files). Extracting them produced **528 files** (527 package files plus `Note.txt`). Hashing that extraction found **503 unique files**. **24 duplicate groups** explained **25 redundant copies**.
- **Everything from the source packages is published in this event folder:**
  - **16 English write-ups**, one at `DrWeb-CTF-2026/<Challenge>/README.md`, listed in the [Write-Up Index](#write-up-index).
  - **217 attachments** and **4 image assets** (plus 13 `.gitkeep` placeholders) under `attachments/` and `assets/`.
  - **29 original source files** under `source/original/`: 15 untouched outer archives (the raw delivered `.zip`/`.rar` packages) plus all 14 files of the original `ReallyBadChe/` folder.
  - **527 extracted files** under `source/extracted/`: the complete extraction of every outer package, including nested archives, executables, APKs, DEX/native libraries, bytecode, PDFs, databases, and raw binary dumps.
  - **296 unpacked files** under `source/unpacked/`: the contents of **28 unique nested archives** (23 unique archives from the extracted trees plus 5 archives inside `ReallyBadChe/`), unpacked again with the password `drweb`. Some archives appear many times; identical content is recognized by SHA-256 and unpacked once. PGP-encrypted `.tar.gz` handouts were decrypted and extracted, and their decrypted plaintext `.tar.gz` is kept in the same folder. `.apk`, `.pyz`, and `.enc`/`.encrypted` payloads are kept as files and not unpacked further.
  - [`source-manifest.tsv`](source-manifest.tsv): an 853-row manifest with every file under `source/` plus `Note.txt`. The column schema is in the repository README under [Source Material and Manifest](../README.md#source-material-and-manifest).
- **Integrity and size:** files under `source/extracted/` and `source/original/` are byte-for-byte copies of the delivered and extracted material. Unpacked files were checked during extraction by archive CRC/AES authentication (ZIP), RAR/7z integrity checks, and gzip/tar checks. The manifest records sizes and SHA-256 digests for independent checking. The largest file in this event is the untouched [`EverlastingReverse_Solution.zip`](EverlastingReverse/source/original/EverlastingReverse_Solution.zip) outer archive (52.7 MB; above GitHub's 50 MB recommendation but below its 100 MB hard limit). Every file is below 100 MB.
- **Windows Defender note:** Microsoft Defender detects `Pytuition/source/unpacked/Pytuition_7z/part2.bin` as `Trojan:Win32/Egairtigado!rfn`. It can be quarantined on checkout. The file is committed in Git as blob `130f118b9fb73cd3eccaeba97d6df15d320378a1` (6,127,616 bytes, SHA-256 `56690a393be324e4e8f13fdbe038aefcf654d55d1e6610ff3b0394ad33a30ca9`). The encrypted original `Pytuition.7z` and the complete extracted package are also published, so the binary can always be rebuilt locally by extracting `Pytuition.7z` with the password `drweb`.
- The originals in the source location are unchanged. No original file was modified or deleted.
- **Metadata kept in source artifacts:** files under `source/` are published exactly as delivered and are not cleaned. Some original artifacts keep their source metadata, such as the source author's handle in the eBEEF3.14f front matter and original local Windows workspace paths in the ReallyBadChess notes.
- **Credential-like strings:** the only credential-like strings in the challenge material are the intentional challenge password (`drweb`), CTF flags, and public CTF contact addresses. No private keys or personal credentials were found.

## Challenge Categories

All 16 challenges are grouped as **Reverse Engineering** (analytical). The sources usually did not keep official category labels. The subcategories below are analytical groups that help readers navigate by technique.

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

## Challenge Statistics

| Metric | Value |
| --- | ---: |
| Challenge `README.md` write-ups | 16 |
| Published attachments | 217 |
| Published image assets | 4 (+ 13 `.gitkeep` placeholders) |
| Original source files under `source/original/` | 29 |
| Extracted source files under `source/extracted/` | 527 |
| Unpacked nested-archive files under `source/unpacked/` | 296 (from 28 unique archives) |
| Rows in `source-manifest.tsv` | 853 |
| Files in the 16 challenge directories | 1,102 (1,101 on disk + `part2.bin` stored as a git blob) |
| Total files in this event directory | 1,105 (challenge directories + this README + manifest + `Note.txt`) |

## Challenge Status

Status reflects the evidence in each challenge write-up. It is not a claim of official scoreboard acceptance unless the write-up says so.

| Status | Count | Challenges |
| --- | ---: | --- |
| **Solved** | 15 | [ABitConfused](ABitConfused/README.md), [Another YARA Task](AnotherYARATask/README.md), [BadWebble](BadWebble/README.md), [eBEEF3.14f](eBEEF3.14f/README.md), [EMUtreshka (Matryoshka)](EMUtreshka/README.md), [EverlastingReverse](EverlastingReverse/README.md), [LeClassique](LeClassique/README.md), [MePoem](MePoem/README.md), [Pytuition](Pytuition/README.md), [Readme.txt](ReadmeTxt/README.md), [RUSTirizeMe](RUSTirizeMe/README.md), [SmallMac](SmallMac/README.md), [Unbeatable](Unbeatable/README.md), [WeNeedYOU](WeNeedYOU/README.md), [WhoFramedMontyPython (Unstoppable)](WhoFramedMontyPython/README.md) |
| **Solved with caveat** | 0 | — |
| **Unresolved** | 1 | [ReallyBadChess](ReallyBadChess/README.md) |

**Status definitions:**

- **Solved** - the flag is recovered, and the write-up shows its derivation or a solver check from the challenge logic.
- **Solved with caveat** - the flag is documented, but there is a real limitation: an unvalidated reconstruction, an unproven derivation, missing tooling, or a runtime value taken from the source write-up.
- **Unresolved** - no accepted competition flag is confirmed by the available evidence. Reproducible intermediate results are documented, but no candidate is promoted to a final flag.

### Limitations and Unresolved Findings

- **ReallyBadChess (Unresolved):** the move sequence and a 28-byte decoded text (`DrwEb{R3e3@1lY_b-D_<[-]e5S!}`) can be reproduced, but an accepted competition flag has not been confirmed in the available evidence. A case-normalized candidate from the earlier English write-up (`DrWeb{r3E3@1ly_B-d_<[-]E5s!}`) is unconfirmed. Open points: the exact accepted flag string, the intended Unicode character at `F4`, the meaning of the `"It was in every soviet ...!"` clue, whether a second step follows the map reading, and whether the checker is static or regex-based.
- **Another YARA Task:** the original rule is kept unchanged and does not compile. The write-up documents every repair needed to run it, and the repaired rule matches a 505-byte carrier under YARA 4.5.4.
- **Tooling notes:** some helper scripts for Pytuition, Readme.txt, and Unbeatable expect locally extracted binaries or an external `7z`/`libarchive` dependency. All original archives and extracted binaries are published under `source/`. If a helper script expects its original working layout, extract the matching archive with the password `drweb`.

## Write-Up Index

Challenges are listed alphabetically. `Category` is analytical (see [Challenge Categories](#challenge-categories)). `Status` follows the definitions in [Challenge Status](#challenge-status). Each row links with a relative path to that challenge's `README.md`.

| Challenge | Category | Status | Write-Up |
| --- | --- | --- | --- |
| ABitConfused | Reverse Engineering | Solved | [README.md](ABitConfused/README.md) |
| Another YARA Task | Reverse Engineering | Solved | [README.md](AnotherYARATask/README.md) |
| BadWebble | Reverse Engineering | Solved | [README.md](BadWebble/README.md) |
| eBEEF3.14f | Reverse Engineering | Solved | [README.md](eBEEF3.14f/README.md) |
| EMUtreshka (Matryoshka) | Reverse Engineering | Solved | [README.md](EMUtreshka/README.md) |
| EverlastingReverse | Reverse Engineering | Solved | [README.md](EverlastingReverse/README.md) |
| LeClassique | Reverse Engineering | Solved | [README.md](LeClassique/README.md) |
| MePoem | Reverse Engineering | Solved | [README.md](MePoem/README.md) |
| Pytuition | Reverse Engineering | Solved | [README.md](Pytuition/README.md) |
| Readme.txt | Reverse Engineering | Solved | [README.md](ReadmeTxt/README.md) |
| ReallyBadChess | Reverse Engineering | Unresolved | [README.md](ReallyBadChess/README.md) |
| RUSTirizeMe | Reverse Engineering | Solved | [README.md](RUSTirizeMe/README.md) |
| SmallMac | Reverse Engineering | Solved | [README.md](SmallMac/README.md) |
| Unbeatable | Reverse Engineering | Solved | [README.md](Unbeatable/README.md) |
| WeNeedYOU | Reverse Engineering | Solved | [README.md](WeNeedYOU/README.md) |
| WhoFramedMontyPython (Unstoppable) | Reverse Engineering | Solved | [README.md](WhoFramedMontyPython/README.md) |

## References

- [CTF Write-Up Repository README](../README.md) - repository-wide rules, documentation standards, and the source manifest schema.
- [`source-manifest.tsv`](source-manifest.tsv) - source list with byte sizes and SHA-256 digests for every published source file and `Note.txt`.
- [`Note.txt`](Note.txt) - preserved helper note with the GPG extraction command and the archive password `drweb`.
- [Preserved eBEEF3.14f source write-up](eBEEF3.14f/source/extracted/eBEEF3.14f_Writeup/writeup.md) - original front matter with event, date, category, and difficulty.
- [ReallyBadChess investigation notes](ReallyBadChess/attachments/ReallyBadChess_Master_EN.md) - preserved notes on the unresolved flag and the event label.
- Each challenge `README.md` has its own `References` section with the external sources used for that challenge.

## Navigation

- **Breadcrumb:** [Repository README](../README.md) <-> Dr.Web CTF 2026 Event README <-> Challenge `README.md`
- **Repository level:** [Repository Overview](../README.md#repository-overview), [CTF Events Index](../README.md#ctf-events-index), [Documentation Standards](../README.md#documentation-standards)
- **Event level:** [Event Overview](#event-overview), [Event Information](#event-information), [Challenge Categories](#challenge-categories), [Challenge Statistics](#challenge-statistics), [Challenge Status](#challenge-status), [Write-Up Index](#write-up-index)
- **Verification resources:** [`source-manifest.tsv`](source-manifest.tsv), [`Note.txt`](Note.txt)
- Each challenge `README.md` links back to this event README. This event README links back to the [repository README](../README.md).

### Usage and Safety Notes

- **Static analysis only:** no unknown executable, APK, ELF, Mach-O, C64 program, or challenge archive was run on the host. Archives were only listed, decrypted, and unpacked. Small verification scripts were run only on preserved text, algorithm reconstructions, and extracted data.
- **Untrusted content warning:** `source/` intentionally contains live malicious or suspicious binaries and payloads (for example `RUSTirizeMe/source/unpacked/RUSTirizeMe_rar/not_a_stealer.exe`, `ReadmeTxt/.../Crypt.exe` and `readme.txt`, `EverlastingReverse/source/unpacked/EverlastingReverse_rar/game.exe`, `eBEEF3.14f/source/unpacked/eBEEF3_14f_tar_gz/flag_guard`, `BadWebble/source/unpacked/BadWebble_tar_gz/BadWebble.elf`, `ABitConfused/source/unpacked/ABitConfused_rar/DearApplicants_10.exe`, `WeNeedYOU/source/unpacked/WeNeedYOU_zip/quiz.apk`, `LeClassique/source/unpacked/LeClassique_zip/app-release.apk`, `Unbeatable/source/unpacked/Unbeatable_zip/unbeatable.prg`, and `WhoFramedMontyPython/source/unpacked/WhoFramedMontyPython_7z/monty`), encrypted payloads, and password-protected archives. Treat everything under `source/` as untrusted evidence. Do not run any sample. Do not open documents with macros or scripts enabled. Do dynamic analysis only in an isolated virtual machine.
- **Windows Defender:** as noted under [Source Inventory and Publication Scope](#source-inventory-and-publication-scope), Defender flags `Pytuition/source/unpacked/Pytuition_7z/part2.bin` as `Trojan:Win32/Egairtigado!rfn`. If checkout reports a quarantined or missing file, check the other files against `source-manifest.tsv` or extract `Pytuition.7z` again with the password `drweb`.
- **Safety:** an EMUtreshka Brainfuck block decodes to the malicious decoy `sudo rm -rf /*`. It is documented as data and must never be run.
- **Flags and passwords:** CTF flags are published on purpose as part of the solutions. They are not credentials. Do not reuse the challenge password (`drweb`) or any key material outside CTF study.
- **Links and preserved READMEs:** all links in this event README and in the challenge `README.md` files are relative paths (except external references in `References` sections). Original `README.md`/`writeup.md` files inside source packages under `source/` and `ReadmeTxt/attachments/evidence/README.md` are source artifacts, not part of the authored documentation.
- **License / reuse:** no license file came with the source packages. Treat the write-ups and scripts as study material and keep the attribution to the original sources listed in each challenge's `Original Source` section.

---

[Repository README](../README.md) · [Source manifest](source-manifest.tsv)
