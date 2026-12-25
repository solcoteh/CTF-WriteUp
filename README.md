# CTF Write-Up Repository

This repository holds English write-ups for CTF challenges. It also holds the files that go with them: scripts, evidence, images, and the original source packages.

> These write-ups are for people who want to learn and are still learning to read English.

A CTF ("Capture The Flag") is a security contest. A contest has many small puzzles. Each puzzle is called a challenge. For each challenge, I write one page that explains how I solved it and why each step works.

Everything is grouped by event. One event has one folder. Each event folder has its own README. Each challenge has its own README too. The repository can grow to many events, years, and categories. No single contest defines it.

## Repository Overview

This repository is a long-term archive of CTF write-ups. Each event folder is self-contained. It holds:

- an event-level `README.md` with the event overview, information, categories, statistics, challenge status, write-up index, references, and navigation;
- one challenge folder per challenge, each with a complete `README.md` write-up (not a summary and not a redirect);
- challenge support files under `assets/` and `attachments/`, such as solver scripts, evidence, analysis notes, and images;
- the complete published source material under `source/`: the original package, the full outer extraction, and nested archives unpacked again;
- an event-level `source-manifest.tsv` with the byte size and SHA-256 digest of every published source file, plus any preserved helper notes.

There are three levels of documentation. They are independent:

1. **Repository-level README** (`README.md`) - this file. It covers the whole repository: overview, structure, event index, navigation, documentation rules, and how to add an event.
2. **Event-level README** (`EventName-YYYY/README.md`) - all documentation for one event, including its challenge index and status.
3. **Challenge-level README** (`EventName-YYYY/ChallengeName/README.md`) - the complete standalone write-up for one challenge.

The current events are in the [CTF Events Index](#ctf-events-index). Details about an event live in that event's README. I do not copy them here.

The `CyLabAcademy/` folder holds write-ups for CyLab Academy challenges, organized by category. The current General Skills index is [CyLabAcademy/GeneralSkills/README.md](CyLabAcademy/GeneralSkills/README.md).

## Repository Structure

```text
CTF-WriteUp/
├── README.md                           # Repository-level README (this file)
├── DrWeb-CTF-2026/
│   ├── README.md                       # Event-level README
│   ├── source-manifest.tsv             # Event source inventory (size + SHA-256)
│   ├── Note.txt                        # Preserved event-level helper note
│   └── ChallengeName/                  # One directory per challenge
│       ├── README.md                   # Challenge-level write-up
│       ├── assets/                     # Images/media (or .gitkeep if none)
│       ├── attachments/                # Selected scripts, evidence, and notes
│       └── source/
│           ├── original/               # Delivered package, untouched
│           ├── extracted/              # Complete outer extraction
│           └── unpacked/               # Recursively unpacked nested archives
├── CyLabAcademy/
│   └── GeneralSkills/                  # CyLab Academy challenges by category
│       ├── README.md                   # Challenge inventory and index
│       └── Challenge-Name/
│           ├── README.md               # Challenge-level write-up
│           ├── attachments/            # Original challenge files (when any)
│           └── images/                 # Real screenshots
└── Sooud-2026/
    └── ...                             # Event-level README, challenge write-ups, source/
```

| Level | Location | Responsibility |
| --- | --- | --- |
| Repository | `README.md` | Rules for the whole repository: overview, structure, event index, navigation, standards, and how to add events. |
| Event | `EventName-YYYY/README.md` | Event overview and information, categories, statistics, challenge status, write-up index, references, navigation, and safety notes. |
| Challenge | `EventName-YYYY/ChallengeName/README.md` | Complete standalone write-up for one challenge, using the common 11-section template. |
| Challenge materials | `assets/`, `attachments/`, `source/` | Images and media, selected support artifacts, and the complete published source material. |
| Event metadata | `source-manifest.tsv`, helper notes | A machine-readable source list with sizes and SHA-256 digests, plus preserved helper files such as `Note.txt`. |

Every event folder uses the same layout. Challenge lists, categories, statistics, source lists, and limitations belong in that event's README.

## CTF Events Index

| CTF Event | Year | Write-Ups | Documentation |
| --- | ---: | ---: | --- |
| Dr.Web CTF | 2026 | 16 | [Event README](DrWeb-CTF-2026/README.md) |
| Sooud (رویداد صعود) | 2026 | 9 | [Event README](Sooud-2026/README.md) |

Each **Documentation** link opens the event README. That README lists every challenge in the event and links to each write-up. When a new event is published, add one row to this table.

## Navigation Guide

1. Start at the [CTF Events Index](#ctf-events-index) and open the README of the event you want.
2. In the event README, use **Write-Up Index** to open one challenge write-up. Use **Challenge Status** to see caveats and unresolved items.
3. Read the challenge `README.md` for the full write-up. **Related Files and Assets** links to support files and source material. **Original Source** records where the challenge came from.
4. Use the event README's **Navigation** and **References** sections to move between the event index, the challenge write-ups, and verification files such as `source-manifest.tsv`.

All authored READMEs use relative Markdown links. The navigation path is **Repository README <-> Event README <-> Challenge README**.

## Documentation Standards

### Naming and Language

- Event folders use `EventName-YYYY/`, based on the verified event name and year. If the name or year cannot be established from evidence, resolve it before publishing. Do not invent a name or year.
- Challenge folders use a clear CamelCase slug of the challenge name. Use one folder per challenge.
- Each challenge write-up is `README.md`, not `writeup.md`. Original `README.md`/`writeup.md` files inside `source/` packages are preserved archival artifacts. They are not part of the authored documentation.
- All authored documentation is in English, using GitHub Flavored Markdown (UTF-8), with one H1 per file and hierarchical H2/H3 headings.
- Internal links are relative paths inside the repository (external URLs are allowed in `References`). Event details such as challenge names, flags, category tables, source lists, and limitations stay out of the repository-level README.

### Event README Standard

Every `EventName-YYYY/README.md` has these H2 sections, in this order:

1. `Event Overview`
2. `Event Information`
3. `Challenge Categories`
4. `Challenge Statistics`
5. `Challenge Status`
6. `Write-Up Index`
7. `References`
8. `Navigation`

The **Write-Up Index** table has the columns `Challenge | Category | Status | Write-Up`. Every row links to that challenge's `README.md` with a relative path. **Challenge Status** defines each status, gives the counts, and records limitations and unresolved findings clearly.

### Challenge README Standard

Every challenge write-up is an English `README.md` with the same 11-section template, in this order:

| # | Section | Purpose |
| ---: | --- | --- |
| 1 | `# Challenge Name` | One H1 title that matches the challenge name |
| 2 | `## Challenge Information` | Table with `Event`, `Year`, `Category`, `Difficulty`, then a provenance note linking the event README |
| 3 | `## Challenge Description` | The task and the objective |
| 4 | `## Technical Background` | The concepts you need to follow the analysis |
| 5 | `## Analysis Overview` | Step-by-step reconstruction of the solution |
| 6 | `## Key Findings` | Short summary of recovered values, algorithms, and the flag or result |
| 7 | `## Lessons Learned` | Transferable analysis and tooling lessons |
| 8 | `## Defensive Insights` | Detection, hardening, and mitigation advice |
| 9 | `## Related Files and Assets` | Relative links to assets, attachments, `source/`, and the event manifest |
| 10 | `## References` | External sources used by the write-up |
| 11 | `## Original Source` | Original package, original language, materials used, and an editorial note |

Writing rules: use exactly one H1 and the 11 H2 sections in order. Mark analytical or unspecified categories and difficulties honestly. Link the event README from the provenance note. Keep documented caveats and limitations, and never promote unconfirmed candidates to final results. Link every referenced local file with a relative path.

### Source Material and Manifest

- **`source/original/`** - the source package exactly as delivered: the untouched outer archive, or the original source folder when the delivery was a folder.
- **`source/extracted/`** - the complete extraction of the outer package, including nested archives, executables, APKs, bytecode, PDFs, databases, and raw evidence as delivered.
- **`source/unpacked/`** - the contents of nested archives, unpacked again, one folder per unique archive content deduplicated by SHA-256. Encrypted archives are unpacked only with the password given by the event. `.apk`, `.pyz`, and `.enc`/`.encrypted` payloads are kept as files and not unpacked further. Decrypted plaintext `.tar.gz` archives may be kept next to their extracted members.

Each event records its source list in `EventName-YYYY/source-manifest.tsv`, with seven tab-separated columns: `section` (`original`, `extracted`, `unpacked`, or `note`), `challenge`, `repository_path`, `origin`, `detail`, `bytes`, and `sha256`. The manifest covers every file under `source/` plus event-level helper files such as `Note.txt`.

Files under `source/original/` and `source/extracted/` are byte-for-byte copies of the delivered and extracted material. The manifest sizes and SHA-256 digests let anyone verify every published source file. No published file may exceed GitHub's 100 MB hard limit. Files above the 50 MB recommendation are documented in the event README.

### Provenance, Attribution, and Publication Principles

- **Evidence-based attribution.** Event name, year, and challenge attribution come from preserved evidence: source timestamps, front matter, source write-ups, or event-window verification. A reused flag wrapper (for example, a `DrWeb2024`-style prefix) is never evidence of an event year.
- **Honest categories and difficulty.** Use official labels when they are preserved. Otherwise mark categories as analytical and difficulty as `Not Specified`, and record the method in the event README.
- **Originals are preserved.** Source files are published as delivered. They are not cleaned or rewritten. Preserved artifacts may contain original metadata, author handles, or local paths. The event README documents this preserved metadata.
- **Limitations are explicit.** Unresolved flags, unproven derivations, unavailable toolchains, and other evidence gaps are documented in the affected challenge write-ups and summarized in the event README.
- **Static analysis and safety.** Never execute unknown executables, APKs, firmware, bytecode, challenge scripts, or archives during repository work. Treat everything under `source/` as untrusted evidence. Do not enable macros or scripts. Do any dynamic analysis only in an isolated virtual machine. Host antimalware detections and safe regeneration steps are documented in the event README.
- **Flags, passwords, and reuse.** CTF flags and archive passwords are published on purpose as challenge content. They are not credentials. No license file is supplied unless an event README says so. Keep the attribution to the original sources listed in each challenge's `Original Source` section.

## Adding New CTF Events

To add a new event, create its own folder and README, then add one row to the [CTF Events Index](#ctf-events-index). Existing event documentation and this root README do not need to be rewritten.

1. **Confirm attribution.** Establish the event name, year, edition/dates, and challenge list from source evidence. If the name or year cannot be verified, do not invent it. Resolve and document the attribution before creating the folder.
2. **Create the event folder.** Add `EventName-YYYY/` at the repository root, using the standard naming rule.
3. **Write the event README.** Create `EventName-YYYY/README.md` with the required H2 sections (`Event Overview`, `Event Information`, `Challenge Categories`, `Challenge Statistics`, `Challenge Status`, `Write-Up Index`, `References`, `Navigation`) and a relative link back to the repository README.
4. **Create the challenge folders.** Add one `ChallengeName/` folder per challenge, with `README.md`, `assets/`, `attachments/`, and the `source/original/`, `source/extracted/`, and `source/unpacked/` trees as needed. Keep originals untouched and never run unknown binaries.
5. **Write each challenge README.** Use the 11-section template, record provenance and limitations, and link the event README from the provenance note.
6. **Complete the event documentation.** Fill the **Write-Up Index** table with relative README links, categories, and statuses. Document statistics, caveats, and unresolved findings. Record the source list in `EventName-YYYY/source-manifest.tsv`.
7. **Update the repository index and validate.** Add one row to the root **CTF Events Index** with the verified write-up count and a direct link to the event README. Check required headings, relative links and anchors, manifest completeness and digests, unchanged source files, and that no authored `writeup.md` files remain. Then commit.
