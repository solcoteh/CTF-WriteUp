# CTF Write-Up Repository

Repository documentation and reference guide for the CTF write-up collection.

This repository is organized by CTF event. Every event has its own directory (`EventName-YYYY/`) with a **CTF-specific `README.md`**, and every challenge inside that event has its own **`README.md`** containing the complete English write-up. This root README is the repository-wide documentation: it explains the directory layout, naming and publication conventions, the standard write-up template, how complete source material is preserved and verified, and how write-ups for future CTF events are added and indexed.

## Repository Overview

Current contents:

| Metric | Value |
| --- | ---: |
| Events published | 1 (Dr.Web CTF 2026) |
| Event READMEs | 1 |
| Challenge write-ups (`README.md` per challenge) | 16 |
| Original source packages published | 16 |
| Source files under `source/` (all events) | 852 (29 original + 527 extracted + 296 unpacked) |
| Attachments | 198 |
| Image assets | 4 (+ 13 `.gitkeep` placeholders) |
| Total files in repository | 1,087 (including this README and the event README) |

Every event directory is self-contained: its `README.md` carries that CTF's overview, metrics, challenge index, category table, provenance, source publication scope, unresolved findings, and safety notes. Open an event from the [CTF Events Index](#ctf-events-index).

**Every event publication includes:**

- challenge write-ups as `README.md` per challenge, all using the common 11-section template;
- supporting materials under `assets/` and `attachments/` (scripts, evidence, analysis notes);
- the complete source material under `source/` — original package as delivered, full outer extraction, and recursively unpacked nested archives;
- an event-level `source-manifest.tsv` with file sizes and SHA-256 digests for every source file;
- an event-level `README.md` documenting attribution, publication scope, limitations, and safety notes.

## Repository Structure

```text
.
├── README.md                        # repository documentation and reference (this file)
└── DrWeb-CTF-2026/
    ├── README.md                    # Dr.Web CTF 2026 event README
    ├── Note.txt
    ├── source-manifest.tsv
    ├── ABitConfused/
    │   ├── README.md                # challenge write-up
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

A future event follows the same shape:

```text
EventName-YYYY/
├── README.md                        # CTF-specific README (event index, provenance, scope)
├── source-manifest.tsv
├── <optional event-level helpers>   # e.g. Note.txt
└── ChallengeName/
    ├── README.md                    # challenge write-up
    ├── assets/
    ├── attachments/
    └── source/
        ├── original/
        ├── extracted/
        └── unpacked/
```

### Naming and placement conventions

- **Event directories:** `EventName-YYYY/`. If an event or year cannot be established, it belongs in a separately identifiable `UnknownEvent-UnknownYear/` path rather than being guessed into a known event. No challenge currently requires that fallback.
- **Event `README.md`:** `EventName-YYYY/README.md` is the CTF's own README. It contains the event overview, metrics, write-up index, category table, provenance and publication scope, unresolved findings, and safety notes, and links to the root README and to every challenge write-up.
- **Challenge directories:** one directory per challenge inside its event directory, using a clear CamelCase slug of the challenge name (for example `ReadmeTxt` for the title "Readme.txt").
- **Challenge `README.md`:** `EventName-YYYY/ChallengeName/README.md` is the complete, standalone English write-up for that challenge — one `README.md` per challenge directory (not `writeup.md`). Every challenge write-up uses the common 11-section template documented in [Write-Up Standard](#write-up-standard). Source packages under `source/` may also contain their own original `README.md`/`writeup.md` files preserved exactly as delivered; those are archival source artifacts, not the challenge write-ups.
- **`assets/`:** images and other media belonging to the challenge. If the source supplied none, a `.gitkeep` placeholder keeps the directory present.
- **`attachments/`:** selected solver scripts, reproduced evidence logs, extracted text artifacts, disassembly/analysis notes, and preserved source documents. The complete original material is published under `source/`.
- **`source/original/`:** the source package exactly as delivered — the untouched outer archive, or the original source folder when the delivery was a folder (for example `ReallyBadChe/` for ReallyBadChess).
- **`source/extracted/`:** the complete extraction of the outer source package, including nested archives, executables, APKs, bytecode, PDFs, databases, and raw evidence exactly as delivered.
- **`source/unpacked/`:** recursively unpacked contents of nested archives, one directory per unique archive content deduplicated by SHA-256. PGP-encrypted `.tar.gz` handouts are decrypted and extracted, and the decrypted plaintext `.tar.gz` is retained alongside its members. `.apk`, `.pyz`, and `.enc`/`.encrypted` payloads are preserved as files without further unpacking.
- **`source-manifest.tsv`:** a per-event machine-readable inventory of every file under `source/` plus event-level helper files (such as `Note.txt`), recorded with section, challenge, repository path, origin, extraction method, byte size, and SHA-256 hash. See [Source Material and Manifest](#source-material-and-manifest).
- **Event-level helper files:** original helper notes or metadata supplied with the source packages (for example `Note.txt` containing archive extraction commands and passwords) are preserved verbatim at the event directory root and recorded in the event manifest.

## CTF Events Index

| Event | Year | Edition / Dates | Directory | Event README | Challenges |
| --- | ---: | --- | --- | --- | ---: |
| Dr.Web CTF | 2026 | 1405 edition; 7–16 December 2026 (16–25 Azar 1405) | `DrWeb-CTF-2026/` | [README.md](DrWeb-CTF-2026/README.md) | 16 |

Each event directory has its own README with its complete write-up index. When a new CTF is published, add its `EventName-YYYY/` directory and event README, then add a row to this table.

## Write-Up Index

Write-up indexes are maintained per event so this root README remains a repository-wide guide. Each event README lists every challenge in that CTF with its write-up link, primary focus, difficulty, and documented flag/result (including caveats).

| Event | Year | Event Write-Up Index | Challenges |
| --- | ---: | --- | ---: |
| Dr.Web CTF | 2026 | [DrWeb-CTF-2026/README.md — Write-Up Index](DrWeb-CTF-2026/README.md#write-up-index) | 16 |

## Available Categories

Official challenge-card category labels are not always preserved in source packages. Categories are therefore recorded as analytical categories in each event README, alongside technique-based subcategory tables:

| Event | Category Details |
| --- | --- |
| [Dr.Web CTF 2026](DrWeb-CTF-2026/README.md) | [Available Categories](DrWeb-CTF-2026/README.md#available-categories) — 16 Reverse Engineering challenges across 14 technique subcategories |

## Navigation Guide

1. Choose an event from the [CTF Events Index](#ctf-events-index) and open its event README.
2. Read the event README for its overview, write-up index, categories, provenance, source scope, and safety notes.
3. Open a challenge `README.md` for the full technical narrative. Each challenge write-up follows the same 11-section structure so you can jump directly to `Technical Background`, `Analysis Overview`, `Key Findings`, or `Defensive Insights`.
4. Use the "Related Files and Assets" table at the end of each challenge write-up to reach its solver scripts, evidence logs, disassembly notes, images, `source/` directory, and the event `source-manifest.tsv`.
5. Use the "Original Source" section of each write-up for provenance, original language, and publication notes.
6. Use the documentation sections below — [Write-Up Standard](#write-up-standard), [Adding a New CTF Event](#adding-a-new-ctf-event), [Source Material and Manifest](#source-material-and-manifest), [Provenance, Attribution, and Publication Principles](#provenance-attribution-and-publication-principles), and [Verification, Safety, and Usage Notes](#verification-safety-and-usage-notes) — when authoring or reviewing write-ups for future CTFs.

## Direct Links to Write-Ups

### Dr.Web CTF 2026 — [Event README](DrWeb-CTF-2026/README.md)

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

Future events add their own subsection here after their event README and challenge write-ups are in place.

## Write-Up Standard

Every challenge write-up is an English `README.md` inside its challenge directory and uses the same 11-section template, in this order:

| # | Section | Purpose |
| ---: | --- | --- |
| 1 | `# Challenge Name` | H1 title matching the challenge name |
| 2 | `## Challenge Information` | Table with `Event`, `Year`, `Category`, `Difficulty` fields, followed by a provenance note |
| 3 | `## Challenge Description` | Task statement and objective |
| 4 | `## Technical Background` | Concepts needed to understand the analysis |
| 5 | `## Analysis Overview` | Step-by-step reconstruction of the solution |
| 6 | `## Key Findings` | Concise summary of recovered values, algorithms, and flag |
| 7 | `## Lessons Learned` | Transferable analysis and tooling lessons |
| 8 | `## Defensive Insights` | Detection, hardening, and mitigation guidance |
| 9 | `## Related Files and Assets` | Relative links to assets, attachments, `source/`, and the event manifest |
| 10 | `## References` | External sources used by the write-up |
| 11 | `## Original Source` | Original package, original language, materials used, and editorial note |

**Authoring rules:**

- Use exactly one H1 and the 11 H2 sections in the order above; do not use placeholder titles such as `Challenge Name`.
- Provide a `Challenge Information` table with `Event`, `Year`, `Category`, and `Difficulty` rows; state when a label is analytical or `Not Specified`.
- Record provenance and unresolved limitations explicitly; do not promote an unconfirmed candidate to a final flag.
- Link the event README from the provenance note and link every referenced local file in `Related Files and Assets` with relative Markdown paths.
- Keep write-ups in English and reference original-language source documents accurately in `Original Source`.
- Event READMEs use their own standard sections: Event Overview, Event Metrics, Write-Up Index, Available Categories, Provenance, Attribution, and Publication Scope (with Unresolved or Limited Findings), and Verification, Safety, and Usage Notes. Use [Dr.Web-CTF-2026/README.md](DrWeb-CTF-2026/README.md) as the reference implementation.

## Adding a New CTF Event

Future CTF write-ups are added event by event. Each event gets its own `EventName-YYYY/` directory with its own `README.md`; this root README remains the repository-wide guide.

1. **Confirm attribution.** Establish the event name, year, edition/dates, and challenge list from source evidence (timestamps, front matter, announcements). If the event or year cannot be established, use `UnknownEvent-UnknownYear/` rather than guessing.
2. **Create the event directory.** Use `EventName-YYYY/` and place each challenge in a CamelCase `ChallengeName/` subdirectory.
3. **Write the event README.** Create `EventName-YYYY/README.md` with the event overview, metrics, write-up index, categories, provenance/publication scope, unresolved findings, and safety notes (see the Dr.Web CTF 2026 event README as the reference implementation).
4. **Write each challenge README.** Add `ChallengeName/README.md` using the 11-section template, plus `assets/` (with `.gitkeep` if no images) and `attachments/` for selected scripts, evidence, and notes.
5. **Publish the complete source material.** Add `source/original/`, `source/extracted/`, and `source/unpacked/` for every challenge. Keep originals untouched, extract outer packages completely, and recursively unpack nested archives (documenting the archive password in the event README/helper note). Never execute unknown binaries or archives.
6. **Generate the event manifest.** Create `EventName-YYYY/source-manifest.tsv` covering every file under `source/` and any event-level helper file such as `Note.txt` (schema below), with verified byte sizes and SHA-256 digests.
7. **Update the root README.** Add the event to Repository Overview metrics, CTF Events Index, Write-Up Index, Available Categories, and Direct Links to Write-Ups.
8. **Run repository QA.** Verify required headings, relative links and anchors, manifest completeness/hashes, byte-for-byte original/extracted equality, and absence of stale `writeup.md` write-up files before committing.

## Source Material and Manifest

Source material is published in full for archival study, using the same three directory levels in every challenge:

- **`source/original/`:** the source package exactly as delivered — untouched outer archives, or the original source folder when the delivery was a folder (for example `ReallyBadChe/` for ReallyBadChess).
- **`source/extracted/`:** the complete extraction of the outer package, including nested archives, executables, APKs, bytecode, PDFs, databases, and raw evidence exactly as delivered.
- **`source/unpacked/`:** recursively unpacked contents of nested archives, one directory per unique archive content deduplicated by SHA-256. Encrypted challenges are unpacked only with the password documented by the event; `.apk`, `.pyz`, and `.enc`/`.encrypted` payloads are preserved as files without further unpacking. Decrypted plaintext `.tar.gz` archives may be retained alongside their extracted members.

Each event records its source inventory in `EventName-YYYY/source-manifest.tsv`, with seven tab-separated columns:

| Column | Meaning |
| --- | --- |
| `section` | `original`, `extracted`, `unpacked`, or `note` (event-level helper file) |
| `challenge` | Challenge directory name (empty for event-level helpers) |
| `repository_path` | Path relative to the repository root |
| `origin` | Source archive, source folder file, or extraction origin |
| `detail` | Provenance note or extraction method (RAR/7z/ZIP/WinZip-AES/PGP/tar.gz/gzip, archive password) |
| `bytes` | File size in bytes |
| `sha256` | SHA-256 digest of the file |

Files under `source/original/` and `source/extracted/` are byte-for-byte copies of the delivered and extracted material. Unpacked files are verified during extraction by archive CRC/AES authentication, archive integrity checks, and gzip/tar checks. Manifest sizes and SHA-256 digests allow every published file to be verified locally. No single published file may exceed GitHub's 100 MB hard limit; files above the 50 MB recommendation are documented in the event README.

## Provenance, Attribution, and Publication Principles

- **Event attribution is evidence-based.** Each event README records the evidence for its event/year attribution (source timestamps, front matter, preserved announcements, and/or event-window verification). Directory names and provenance notes never rely on a flag wrapper: a `DrWeb2024{...}`-style wrapper can be reused across editions and does not by itself date a challenge.
- **Categories and difficulty are honest.** Official challenge-card labels are used when preserved in the source; otherwise categories are explicitly marked as analytical and difficulty is marked `Not Specified`. The methodology is recorded in the event README.
- **Originals are preserved.** Source files are published as delivered and are not sanitized or rewritten; preserved artifacts may therefore contain original metadata, author handles, local workspace paths, or helper notes. Such metadata is documented in the event README.
- **Findings and limitations are explicit.** Unresolved flags, unproven derivations, missing toolchains, and other limitations are documented in the affected challenge write-ups and summarized in the event README rather than hidden.
- **Standalone event READMEs.** Each event README carries the provenance, source inventory, publication scope, unresolved findings, and safety notes for that event; this root README documents only repository-wide principles and conventions.

## Verification, Safety, and Usage Notes

- **Static analysis only:** repository tooling must never execute unknown executables, APKs, ELF/Mach-O/PE/PRG programs, scripts from archives, or challenge archives. Archives are listed, decrypted, and unpacked only; verification scripts run only against preserved text/algorithm reconstructions and extracted data.
- **Untrusted content warning:** `source/` directories intentionally contain live malicious or suspicious binaries, APKs, bytecode, encrypted payloads, and password-protected archives. Treat everything under `source/` as untrusted evidence: do not execute samples, do not enable macros or scripts in documents, and perform dynamic analysis only in an isolated virtual machine. Each event README lists the notable samples and safety notes for that event.
- **Host security software:** antimalware tools such as Microsoft Defender may detect or quarantine published samples on checkout. Known detections, affected paths, expected Git blob identities, and regeneration steps from the original encrypted archive are documented in the corresponding event README.
- **Flags and passwords:** CTF flags and challenge archive passwords are published intentionally for archival study. They are not credentials; do not reuse them outside CTF study.
- **Links and preserved READMEs:** all links in authored READMEs are relative repository paths (apart from external references in `References` sections). Each challenge `README.md` links back to its event README, and each event README links back to this root README. Original `README.md`/`writeup.md` files inside source packages under `source/` are preserved source artifacts and are not part of the repository's authored write-up hierarchy.
- **License / reuse:** no license file was supplied with the source packages unless noted in an event README. Treat the write-ups, scripts, and source material as study material and preserve attribution to the original sources listed in each challenge's `Original Source` section.
