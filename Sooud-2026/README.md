# Sooud 2026 (رویداد صعود 1405)

This folder is the complete write-up and source collection for the **Sooud 2026** / **رویداد صعود 1405** challenges documented in this repository. Each challenge has its own `README.md` write-up, support folders under `assets/` and `attachments/`, and preserved source material under `source/` where an original package was available.

For repository-wide rules, documentation standards, and how to add a new CTF event, see the [repository README](../README.md).

## Event Overview

**Sooud** (رویداد صعود) was a cybersecurity event/competition in Iran. The landing page for the event platform (`rnicomp.ir`) identified it as "رویداد صعود" and "رویداد صعود ۱۴۰۵" (1405 edition). This event folder documents 9 solved challenges from that event: 6 practical challenges from the preserved zip writeup set and 3 additional session-solved challenges.

The challenges span web access control, JWT trust issues, decision-tree/IDS analysis, log/CTI forensics, vulnerability triage, kernel module build/signing, image metadata forensics, OCI image reverse engineering, and MCP object-level authorization (IDOR/BOLA).

Use the [Write-Up Index](#write-up-index) to open a challenge's `README.md`. Use [Challenge Status](#challenge-status) for evidence/caveat notes.

## Event Information

| Field | Value |
| --- | --- |
| Event | Sooud (رویداد صعود) |
| Year | 2026 |
| Edition / Date context | 1405 edition (as shown on the event landing page: "رویداد صعود ۱۴۰۵") |
| Directory | `Sooud-2026/` |
| Challenges / Write-Ups | 9 |
| Categories | Mixed (Web, DFIR/Threat Intel, AI/Threat Hunting, Vulnerability Management, DevSecOps, Reverse Engineering/Forensics, MCP/API Security) |
| Difficulty | `Not Specified` (not preserved in the available records) |
| Original source languages | Persian prompts/notes; English source code for some delivered packages |
| Source packages | 5 original challenge packages/files preserved under `source/original/` |
| Event-level files | [`README.md`](README.md), [`source-manifest.tsv`](source-manifest.tsv) |

### Attribution and Provenance

- The event name **رویداد صعود** and year context **۱۴۰۵** were confirmed from the event platform landing page title/text (`rnicomp.ir`) during the preserved solve session.
- Challenge names, points, IDs, URLs, and categories were taken from preserved CTFd/platform records and the preserved solve writeups.
- Flags use the event/platform formats observed during the solve (`rni{...}` and `sooud{...}`) and are published here as challenge-solution content.
- Some metadata is incomplete in the preserved record (for example, CTFd IDs for the three session-solved challenges and official category labels for some challenges). Missing fields are marked `Not Specified` and analytical categories are noted.

### Source Inventory and Publication Scope

- **9 English write-ups**, one at `Sooud-2026/<Challenge>/README.md`, listed in the [Write-Up Index](#write-up-index).
- **5 original source artifacts** under `source/original/`: `dist.zip`, `caspian_logs.tar.gz`, `load-the-module-player.tar.gz`, `image.tar.gz`, and `simorgh_yalda.jpeg`.
- **Complete outer extractions** are published under `source/extracted/` for the four archive packages.
- **Nested unpacked content** is published under `source/unpacked/` where applicable (the OCI layer from `image.tar.gz` was unpacked to expose the hidden executable filesystem).
- [`source-manifest.tsv`](source-manifest.tsv) records every file published under `source/` with size and SHA-256 digest.
- Files under `source/original/` and `source/extracted/` are preserved as delivered/extracted. No original challenge files were modified.
- The original event download URL for `simorgh_yalda.jpeg` contained a user-specific token; that token is redacted in documentation. The image file itself is preserved.

## Challenge Categories

Categories below are based on preserved CTFd labels where available, otherwise analytical.

| Category | Related Challenges |
| --- | --- |
| Web / Security Assessment (Access Control) | [The Broken Link](TheBrokenLink/README.md) |
| Web / Vulnerability Identification and Management | [North Start Portal](NorthStartPortal/README.md) |
| AI / Cybersecurity and Threat Hunting | [The Blind Spot](TheBlindSpot/README.md) |
| DFIR / Threat Intelligence | [Operation Shadow Ledger](OperationShadowLedger/README.md) |
| Vulnerability Management / Risk Triage | [Emergency Patch Window](EmergencyPatchWindow/README.md) |
| Secure Software Development Lifecycle / DevSecOps | [Load the Module](LoadTheModule/README.md) |
| Digital Forensics (Image Metadata / EXIF) | [The Simurgh's Hidden Secret on Yalda Night](TheSimurghsHiddenSecretOnYaldaNight/README.md) |
| Reverse Engineering / Container Forensics | [Find It and Run It](FindItAndRunIt/README.md) |
| Web / API Security (MCP IDOR) | [Beyond the MCP Contract](BeyondTheMCPContract/README.md) |

## Challenge Statistics

| Metric | Value |
| --- | ---: |
| Challenge `README.md` write-ups | 9 |
| Original source files under `source/original/` | 5 |
| Extracted source files under `source/extracted/` | 32 |
| Unpacked nested-archive files under `source/unpacked/` | 2 |
| Rows in `source-manifest.tsv` | 39 |
| Total points (CTFd records shown in writeups) | 2550 (including one flag accepted for two 250-point entries) |

## Challenge Status

Status reflects the evidence preserved in each write-up.

| Status | Count | Challenges |
| --- | ---: | --- |
| **Solved** | 9 | [The Broken Link](TheBrokenLink/README.md), [North Start Portal](NorthStartPortal/README.md), [The Blind Spot](TheBlindSpot/README.md), [Operation Shadow Ledger](OperationShadowLedger/README.md), [Emergency Patch Window](EmergencyPatchWindow/README.md), [Load the Module](LoadTheModule/README.md), [The Simurgh's Hidden Secret on Yalda Night](TheSimurghsHiddenSecretOnYaldaNight/README.md), [Find It and Run It](FindItAndRunIt/README.md), [Beyond the MCP Contract](BeyondTheMCPContract/README.md) |
| **Solved with caveat** | 0 | — |
| **Unresolved** | 0 | — |

**Status definitions:**

- **Solved** — the flag/result is recovered and the write-up shows the derivation or service response.
- **Solved with caveat** — solved, but with a documented limitation.
- **Unresolved** — no accepted final flag/result is confirmed by available evidence.

### Limitations and Unresolved Findings

- **Metadata gaps:** CTFd IDs/categories were not preserved for all challenges; where missing, the write-ups use `Not Specified` and/or analytical category labels.
- **Live-service challenges:** several challenges depended on live event services (`rnicomp.ir` / challenge subdomains). The write-ups preserve the observed requests/responses and reconstructed steps, but the services may no longer be available.
- **Redactions:** user-specific platform tokens and MCP session IDs were redacted from documentation. Challenge flags are intentionally preserved as solution content.
- **No dynamic execution of untrusted binaries:** the `Find It and Run It` binary was inspected statically and run only in an isolated bubblewrap sandbox for the documented purpose. The `Load the Module` kernel module was built/signed but not loaded into a host kernel.

## Write-Up Index

| Challenge | Category | Points | Status | Write-Up |
| --- | --- | ---: | --- | --- |
| The Broken Link | Web / Security Assessment (Access Control) | 250 | Solved | [README.md](TheBrokenLink/README.md) |
| North Start Portal | Web / Vulnerability Identification and Management | 250 | Solved | [README.md](NorthStartPortal/README.md) |
| The Blind Spot | AI / Cybersecurity and Threat Hunting | 250+250 | Solved | [README.md](TheBlindSpot/README.md) |
| Operation Shadow Ledger | DFIR / Threat Intelligence | 300 | Solved | [README.md](OperationShadowLedger/README.md) |
| Emergency Patch Window | Vulnerability Management / Risk Triage | 350 | Solved | [README.md](EmergencyPatchWindow/README.md) |
| Load the Module | Secure Software Development Lifecycle / DevSecOps | 500 | Solved | [README.md](LoadTheModule/README.md) |
| The Simurgh's Hidden Secret on Yalda Night | Digital Forensics (Image Metadata / EXIF) | 100 | Solved | [README.md](TheSimurghsHiddenSecretOnYaldaNight/README.md) |
| Find It and Run It | Reverse Engineering / Container Forensics | 300 | Solved | [README.md](FindItAndRunIt/README.md) |
| Beyond the MCP Contract | Web / API Security (MCP IDOR) | 350 | Solved | [README.md](BeyondTheMCPContract/README.md) |

## References

- [CTF Write-Up Repository README](../README.md) - repository-wide rules and documentation standards.
- [`source-manifest.tsv`](source-manifest.tsv) - SHA-256 and size inventory for files published under `source/`.
- Sooud event platform (historical): https://rnicomp.ir/

## Navigation

- **Breadcrumb:** [Repository README](../README.md) <-> Sooud 2026 Event README <-> Challenge `README.md`
- **Repository level:** [Repository Overview](../README.md#repository-overview), [CTF Events Index](../README.md#ctf-events-index), [Documentation Standards](../README.md#documentation-standards)
- **Event level:** [Event Overview](#event-overview), [Event Information](#event-information), [Challenge Categories](#challenge-categories), [Challenge Statistics](#challenge-statistics), [Challenge Status](#challenge-status), [Write-Up Index](#write-up-index)
- **Verification resource:** [`source-manifest.tsv`](source-manifest.tsv)

### Usage and Safety Notes

- **Static analysis first:** challenge binaries/packages were inspected statically. The Find It and Run It ELF was executed only in an isolated bubblewrap sandbox to observe its documented database creation behavior.
- **Do not load untrusted kernel modules:** the Load the Module `.ko` is a challenge artifact/build result; do not load it on a host system.
- **Redactions:** platform access tokens and MCP session IDs are redacted. Do not publish real tokens/session cookies.
- **Flags/passwords:** CTF flags and challenge-provided keys/passwords are preserved as challenge content, not as real credentials.

---

[Repository README](../README.md) · [Source manifest](source-manifest.tsv)
