# CTF Write-Up Repository

Repository-wide documentation and reference guide for this multi-event CTF write-up collection.

This repository publishes complete English write-ups for CTF challenges, together with their supporting materials and source packages. It is organized by CTF event and is designed to grow across events, years, and categories. No single competition defines the repository: each event is isolated in its own directory with a dedicated README, and each challenge has its own standalone `README.md` write-up.

## Repository Overview

The repository serves as a central, long-term archive for CTF write-ups. Every event directory is self-contained and holds:

- an event-level `README.md` with the event's overview, information, categories, statistics, challenge status, write-up index, references, and navigation;
- one challenge directory per challenge, each containing a complete `README.md` write-up rather than a summary or redirect;
- challenge supporting materials under `assets/` and `attachments/`, including solver scripts, evidence, analysis notes, and images;
- the complete published source material under `source/`, covering the original package, the full outer extraction, and recursively unpacked nested archives;
- an event-level `source-manifest.tsv` recording every published source file with its byte size and SHA-256 digest, plus any preserved event-level helper notes.

The three documentation levels are independent:

1. **Repository-level README** (`README.md`) — this file; repository-wide overview, structure, event index, navigation, documentation standards, and the workflow for adding events.
2. **Event-level README** (`EventName-YYYY/README.md`) — all event-specific documentation, including that event's challenge index and status.
3. **Challenge-level README** (`EventName-YYYY/ChallengeName/README.md`) — the complete standalone write-up for one challenge.

Current events are listed in the [CTF Events Index](#ctf-events-index). Event-specific details are maintained in each event README and are intentionally not duplicated here.

## Repository Structure

```text
CTF-WriteUp/
├── README.md                           # Repository-level README (this file)
└── DrWeb-CTF-2026/
    ├── README.md                       # Event-level README
    ├── source-manifest.tsv             # Event source inventory (size + SHA-256)
    ├── Note.txt                        # Preserved event-level helper note
    └── ChallengeName/                  # One directory per challenge
        ├── README.md                   # Challenge-level write-up
        ├── assets/                     # Images/media (or .gitkeep if none)
        ├── attachments/                # Selected scripts, evidence, and notes
        └── source/
            ├── original/               # Delivered package, untouched
            ├── extracted/              # Complete outer extraction
            └── unpacked/               # Recursively unpacked nested archives
```

| Level | Location | Responsibility |
| --- | --- | --- |
| Repository | `README.md` | Repository-wide documentation: overview, structure, events index, navigation, standards, and adding new events. |
| Event | `EventName-YYYY/README.md` | Event overview and information, categories, statistics, challenge status, write-up index, references, navigation, and safety notes. |
| Challenge | `EventName-YYYY/ChallengeName/README.md` | Complete standalone write-up for that challenge, using the common 11-section template. |
| Challenge materials | `assets/`, `attachments/`, `source/` | Images/media, selected supporting artifacts, and complete published source material. |
| Event metadata | `source-manifest.tsv`, helper notes | Machine-readable source inventory with sizes and SHA-256 digests, plus preserved helper files such as `Note.txt`. |

Each event directory follows the same layout. Event-specific challenge lists, categories, statistics, source inventories, and limitations belong in that event's README.

## CTF Events Index

| CTF Event | Year | Write-Ups | Documentation |
| --- | ---: | ---: | --- |
| Dr.Web CTF | 2026 | 16 | [Event README](DrWeb-CTF-2026/README.md) |

Each **Documentation** link opens the event's own README, which indexes every challenge in that event and links to its write-up. When a new event is published, add one row to this table.

## Navigation Guide

1. Start at the [CTF Events Index](#ctf-events-index) and open the event README for the event you need.
2. Use the event README's **Write-Up Index** to open an individual challenge write-up, and its **Challenge Status** section to check documented caveats and unresolved findings.
3. Read the challenge `README.md` for the full write-up. Its **Related Files and Assets** section links to supporting files and source material, and its **Original Source** section records provenance.
4. Use the event README's **Navigation** and **References** sections to move between the event index, challenge write-ups, and verification resources such as `source-manifest.tsv`.

All authored READMEs use relative Markdown links and follow the navigation path **Repository README ↔ Event README ↔ Challenge README**.

## Documentation Standards

### Naming and Language

- Event directories use `EventName-YYYY/`, based on the verified event name and year. If the event name or year cannot be established from evidence, it must be resolved before publication; do not fabricate a name or year.
- Challenge directories use a clear CamelCase slug of the challenge name, with one directory per challenge.
- Each challenge's write-up is `README.md`, not `writeup.md`. Original `README.md`/`writeup.md` files inside `source/` packages are preserved archival artifacts, not part of the authored documentation hierarchy.
- All authored documentation is written in professional English using GitHub Flavored Markdown (UTF-8), with one H1 per file and hierarchical H2/H3 headings.
- Internal links are relative, repository-contained paths (apart from external URLs in `References` sections). Event-specific details such as challenge names, flags, category tables, source inventories, and limitations are kept out of the repository-level README.

### Event README Standard

Every `EventName-YYYY/README.md` contains these H2 sections, in order:

1. `Event Overview`
2. `Event Information`
3. `Challenge Categories`
4. `Challenge Statistics`
5. `Challenge Status`
6. `Write-Up Index`
7. `References`
8. `Navigation`

The **Write-Up Index** table uses the columns `Challenge | Category | Status | Write-Up`, and every row links with a relative path to that challenge's `README.md`. **Challenge Status** defines each status, summarizes counts, and records limitations or unresolved findings explicitly.

### Challenge README Standard

Every challenge write-up is an English `README.md` with the same 11-section template, in this order:

| # | Section | Purpose |
| ---: | --- | --- |
| 1 | `# Challenge Name` | Single H1 title matching the challenge name |
| 2 | `## Challenge Information` | Table with `Event`, `Year`, `Category`, `Difficulty`, followed by a provenance note linking the event README |
| 3 | `## Challenge Description` | Task statement and objective |
| 4 | `## Technical Background` | Concepts needed to understand the analysis |
| 5 | `## Analysis Overview` | Step-by-step reconstruction of the solution |
| 6 | `## Key Findings` | Concise summary of recovered values, algorithms, and flag/result |
| 7 | `## Lessons Learned` | Transferable analysis and tooling lessons |
| 8 | `## Defensive Insights` | Detection, hardening, and mitigation guidance |
| 9 | `## Related Files and Assets` | Relative links to assets, attachments, `source/`, and the event manifest |
| 10 | `## References` | External sources used by the write-up |
| 11 | `## Original Source` | Original package, original language, materials used, and editorial note |

Authoring rules: use exactly one H1 and the 11 H2 sections in order; mark analytical or unspecified categories and difficulties honestly; link the event README from the provenance note; preserve documented caveats and limitations without promoting unconfirmed candidates to final results; link every referenced local file with a relative path.

### Source Material and Manifest

- **`source/original/`** — the source package exactly as delivered: the untouched outer archive, or the original source folder when the delivery was a folder.
- **`source/extracted/`** — the complete extraction of the outer package, including nested archives, executables, APKs, bytecode, PDFs, databases, and raw evidence as delivered.
- **`source/unpacked/`** — recursively unpacked contents of nested archives, one directory per unique archive content deduplicated by SHA-256. Encrypted archives are unpacked only with the password documented by the event. `.apk`, `.pyz`, and `.enc`/`.encrypted` payloads are preserved as files without further unpacking; decrypted plaintext `.tar.gz` archives may be retained alongside their extracted members.

Each event records its source inventory in `EventName-YYYY/source-manifest.tsv` with seven tab-separated columns: `section` (`original`, `extracted`, `unpacked`, or `note`), `challenge`, `repository_path`, `origin`, `detail`, `bytes`, and `sha256`. The manifest covers every file under `source/` plus event-level helper files such as `Note.txt`.

Files under `source/original/` and `source/extracted/` are byte-for-byte copies of the delivered and extracted material. The manifest sizes and SHA-256 digests allow independent verification of every published source file. No published file may exceed GitHub's 100 MB hard limit; files above the 50 MB recommendation are documented in the event README.

### Provenance, Attribution, and Publication Principles

- **Evidence-based attribution.** Event name, year, and challenge attribution are based on preserved evidence such as source timestamps, front matter, source write-ups, or event-window verification. Reused flag wrappers (for example, a `DrWeb2024`-style prefix) are never treated as evidence of an event year.
- **Honest categories and difficulty.** Official labels are used when preserved; otherwise categories are marked as analytical and difficulty is marked `Not Specified`, with the methodology recorded in the event README.
- **Originals are preserved.** Source files are published as delivered and are not sanitized or rewritten. Preserved artifacts may therefore contain original metadata, author handles, or local paths; the event README documents such preserved metadata.
- **Limitations are explicit.** Unresolved flags, unproven derivations, unavailable toolchains, and other evidence gaps are documented in the affected challenge write-ups and summarized in the event README.
- **Static analysis and safety.** Never execute unknown executables, APKs, firmware, bytecode, challenge scripts, or archives during repository work. Treat everything under `source/` as untrusted evidence; do not enable macros or scripts, and perform any dynamic analysis only in an isolated virtual machine. Host antimalware detections and safe regeneration steps are documented in the event README.
- **Flags, passwords, and reuse.** CTF flags and archive passwords are published intentionally as challenge content, not credentials. No license file is supplied unless noted in an event README; preserve attribution to the original sources listed in each challenge's `Original Source` section.

## Adding New CTF Events

A new event is added by creating its own directory and README, then adding one row to the [CTF Events Index](#ctf-events-index). Existing event documentation and this root README do not need to be rewritten.

1. **Confirm attribution.** Establish the event name, year, edition/dates, and challenge list from source evidence. If the name or year cannot be verified, do not fabricate it; resolve and document the attribution before creating the directory.
2. **Create the event directory.** Add `EventName-YYYY/` at the repository root, using the standard naming convention.
3. **Write the event README.** Create `EventName-YYYY/README.md` with the required H2 sections (`Event Overview`, `Event Information`, `Challenge Categories`, `Challenge Statistics`, `Challenge Status`, `Write-Up Index`, `References`, `Navigation`) and a relative link back to the repository README.
4. **Create the challenge directories.** Add one `ChallengeName/` directory per challenge with `README.md`, `assets/`, `attachments/`, and the `source/original/`, `source/extracted/`, and `source/unpacked/` trees as applicable. Preserve originals untouched and keep unknown binaries unexecuted.
5. **Write each challenge README.** Use the 11-section template, record provenance and limitations, and link the event README from the provenance note.
6. **Complete the event documentation.** Fill the **Write-Up Index** table with relative README links, categories, and statuses; document statistics, caveats, and unresolved findings; record the source inventory in `EventName-YYYY/source-manifest.tsv`.
7. **Update the repository index and validate.** Add one row to the root **CTF Events Index** with the verified write-up count and a direct link to the event README. Validate required headings, relative links and anchors, manifest completeness and digests, unchanged source files, and the absence of authored `writeup.md` files before committing.
