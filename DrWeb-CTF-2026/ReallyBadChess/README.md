# ReallyBadChess

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering — chess steganography (analytical) |
| Difficulty | Not Specified |

> **Provenance note.** The source package dates the challenge to the Dr.Web CTF 2026 (1405) event window. The official announcements preserved in the investigation list two wrappers, `DrWeb{FLAG}` and `DrWeb2024{FLAG}`; neither wrapper determines the event year. Category and difficulty are analytical. See the [repository README](../../README.md).

> **Status warning.** The move sequence and a 28-byte decoded string are strongly reproducible from the supplied files. **An accepted competition flag has not been confirmed.** The detailed investigation in [attachments/ReallyBadChess_Master_EN.md](attachments/ReallyBadChess_Master_EN.md) reports that the literal result and tested wrapped versions were rejected, while an earlier write-up proposed a different case-normalized candidate without a saved judge acceptance. Both are documented below.

## Challenge Description

The handout `ReallyBadChess.tar.gz` is a Linux challenge package. Its outer layer is GPG-symmetrically encrypted (AES-256) with the password `drweb`; decrypting it produces a normal gzip-compressed tar archive containing three files:

| File | Size | SHA-256 |
| --- | ---: | --- |
| `ReallyBadChess` | 88,376 bytes | `f344ef67...` |
| `hint.png` | 44,750 bytes | `8d61bad47cd19ef4ba8b5255ad6d234b535e2deb1412a8cb47cfd61e4eb7cea6` |
| `map.png` | 70,104 bytes | `9cefbc8d50e66906beacc4a17cd68cbd689df495d05cd81d6ce7f5a7c1773c4a` |

The binary is an x86-64 Linux PIE chess program. It stores a fixed 40-turn sequence of moves; `hint.png` gives case rules for king and pawn moves, and `map.png` maps the 8×8 chessboard squares to characters on a keyboard-like layout. The solver must reverse the binary's hidden move tables, replay the game, decode the white-player destinations through the board map, and apply backspace events.

No full prose challenge-card text was preserved in the package. The investigation records that the live challenge card listed the archive under `Unix` and showed zero solves at the time it was checked; that is a time-specific observation, not a current status claim.

## Technical Background

- **GPG-wrapped tar archive.** The `.tar.gz` extension is misleading at the outermost layer: the bytes are OpenPGP symmetric-encrypted data. Decryption with `drweb` yields `clear.tar.gz`, then a three-member tar archive.
- **Hidden tables in the ELF.** At least five routines matter:
  - `sub_3b42` builds the board and three ordered 40-record move tables: bot starting squares, encoded white-player records (piece, file, rank), and bot destinations.
  - `sub_913c` creates the initial board.
  - `sub_e25e` checks a player move.
  - `sub_f302` performs the bot move.
  - `sub_8398` compares the expected move sequence.
- **Encoded ranks.** White-player records store a piece letter, a file letter, and a shifted rank character. The source documents give the transform as `encoded_row = ((real_row + 4) % 8) + 1` and the inverse as `real_row = ((encoded_row + 2) % 8) + 1`. Equivalently, from the stored ASCII character `c`, `board_rank = ((ord(c) - 0x2e) % 8) + 1`.
- **Board map and case rules.** `map.png` assigns a character to each square. `hint.png` states that the king produces uppercase letters and the pawn produces lowercase letters. The `H1` square is `BACKSPACE`. An earlier write-up also applies a capture-dependent rule: keep the case when the destination square held a piece before the move, and toggle the case when it did not.
- **Fixed bot, not a chess engine.** The bot plays scripted moves rather than evaluating chess positions, making the whole sequence deterministic and replayable.

## Analysis Overview

### 1. Decrypt and verify the archive

The encrypted input is 141,090 bytes (SHA-256 `8e51714f...`); the decrypted `clear.tar.gz` is 140,995 bytes (SHA-256 `18a37b78...`). After GPG decryption with `drweb`, the tar listing contains exactly three ordinary files and no links. Extracted hashes were checked against the copies in the source package and match.

### 2. Read the visual hints

[assets/hint.png](assets/hint.png) shows a king silhouette with the instruction "THE KING DOES FLAG LIKE THIS" and a pawn silhouette with a lowercase-case instruction, establishing king → uppercase and pawn → lowercase. [assets/map.png](assets/map.png) is an 8×8 board of keyboard characters; the bottom-right square `H1` is marked `BACKSPACE`.

The source investigation warns that PNG pixels cannot prove which Unicode dash character the designer originally intended at square `F4`. The English write-up treats it as the ASCII hyphen `-`. That glyph ambiguity is one of the unresolved points.

### 3. Recover the three move tables

Disassembly of the constructor and move-check routines identifies three aligned groups of 40 records. For each white turn:

1. Read the piece type from the encoded white-player record.
2. Convert the stored rank to the real board rank.
3. Map the destination square through `map.png`.
4. Apply the case rule for the moving piece.
5. If the destination is `H1`, emit a Backspace event.

The rank transform and its inverse were checked against all 40 stored records. The complete 40-row player-move table and bot tables are reproduced in the appendices of [attachments/ReallyBadChess_Master_EN.md](attachments/ReallyBadChess_Master_EN.md) and [attachments/ReallyBadChess_Writeup_EN.md](attachments/ReallyBadChess_Writeup_EN.md).

### 4. Replay the game in a sandbox

The reconstructed initial board has White with a king on `A1` and a pawn on `H1`, while Black fills ranks 3–8 in a non-standard dense pattern. The menu accepts `n` (new game), `m` (move), source and destination squares on separate lines, and `q` (quit). An input file for all 40 white moves was generated and replayed against the original unmodified binary using a Linux launcher restricted with `libseccomp` after Bubblewrap and Landlock attempts failed in the environment.

The recorded run exited with status 0 after about two minutes (the bot pauses three seconds per turn) and produced 371,071 bytes of stdout. Static extraction and replay agreed on all 40 turns for both sides. The game ends with a white-win message containing the unresolved clue:

```text
It was in every soviet ...!
```

The binary has a shortcut branch that reaches the end-of-game message once the move count and side match, so the win message alone does not prove that a candidate flag is accepted. The English write-up reports that changing only the last white destination from `C3` to `D8` still produced the same white-win message.

### 5. Extract the text and apply Backspace

Reading the 40 white destinations and applying the hint case rule produces this raw event stream (`\x08` is one Backspace event):

```text
Dr.\x08wEb{R<\x083e3w\x08@1lY_b+\x08-8\x08D_<[-]'\x08e5S!}
```

The six Backspaces occur at turns 4, 11, 16, 24, 27, and 35, removing the characters `.`, `<`, `w`, `+`, `8`, and `'` respectively. The resulting direct 28-byte text is:

```text
DrwEb{R3e3@1lY_b-D_<[-]e5S!}
```

Its SHA-256 is `3fb3168414a95f993cffc00350fd2e368d0604093c6c2a20225cc7c1d7ca3524`.

The earlier English write-up applies an additional capture-dependent case toggle at this point (keep case on captures, reverse case on non-captures) and obtains:

```text
DrWeb{r3E3@1ly_B-d_<[-]E5s!}
```

The merged master investigation keeps the direct map/hint result as the reproducible output and records that acceptance of the case-normalized variant is not established by saved submission logs. It also records that the earlier English write-up listed `DrWeb{R3e3@1lY_b-D_<[-]e5S!}` as another tried candidate.

### 6. Submission history and open questions

The official announcement preserved in the package listed the two wrappers `DrWeb{FLAG}` and `DrWeb2024{FLAG}`. The recorded participant history includes:

| Candidate | Basis | Reported outcome |
| --- | --- | --- |
| `DrwEb{R3e3@1lY_b-D_<[-]e5S!}` | Literal map/hint output | Reported rejected as the original extracted candidate |
| `DrWeb{R3e3@1lY_b-D_<[-]e5S!}` | Official wrapper around the literal body | Rejection reported after correcting the prefix |
| `DrWeb2024{R3e3@1lY_b-D_<[-]e5S!}` | Second official wrapper around the literal body | Explicitly reported submitted and rejected with `Incorrect flag` |
| `DrWeb{R3e3@1lY_b-D_<-e5S!}` | Removing brackets in `[-]` | Rejection reported after the bracket-removal suggestion |
| `DrWeb{r3E3@1ly_B-d_<[-]E5s!}` | Earlier write-up's capture-based case toggle | No saved judge acceptance in the package |

Actual submission request bodies were not captured, so this rejection history is participant-reported rather than a preserved server request/response log.

## Key Findings

- **Reproducible 28-byte decoded text:** `DrwEb{R3e3@1lY_b-D_<[-]e5S!}` (28 ASCII bytes, no newline; SHA-256 `3fb3168414a95f993cffc00350fd2e368d0604093c6c2a20225cc7c1d7ca3524`)
- **Case-normalized candidate from the earlier English write-up:** `DrWeb{r3E3@1ly_B-d_<[-]E5s!}` — **unconfirmed**
- **Accepted competition flag:** **Unknown / not confirmed** in the available evidence
- **Archive facts:** `ReallyBadChess` 88,376 bytes; `hint.png` 44,750 bytes; `map.png` 70,104 bytes; three-member GPG-protected tar archive
- **Move sequence:** 40 white turns, fixed bot responses, six Backspace events at turns 4, 11, 16, 24, 27, and 35
- **Unresolved questions:** exact accepted flag string; whether a second step follows the map reading; meaning of the `"It was in every soviet ...!"` clue; original intended Unicode character at `F4`; whether the checker is static or regex; whether a different archive/card version exists

## Lessons Learned

- A reproducible decoding is not the same as an accepted flag. Keeping those claims separate is essential when submission logs are missing.
- A game's "win" message may be triggered by a shortcut branch and is weak evidence of correctness. Validation requires the actual judge or a verified local comparator.
- Sandboxed replay with syscall filtering can confirm move tables without trusting or exposing the host, but failed isolation attempts (Bubblewrap, Landlock) must be documented rather than hidden.
- Image glyphs can carry ambiguity. A single pixel-rendered dash may represent ASCII hyphen, Unicode hyphen, minus, or another dash; manual character swaps are not a reproducible decoding rule.
- Preserving raw intermediate streams (all 40 events, not just the final 28 characters) is necessary to test any new hypothesis about case, brackets, or punctuation.
- The year wrapper cannot be inferred from archive dates or habit; official announcements must be checked, and here both wrappers were announced.

## Defensive Insights

- Do not rely on terminal rendering or a local win banner as proof of a successful check; verification logic must compare against an authoritative validator.
- For CTF organizers and software authors, flag validators should return consistent, auditable outcomes and should not contain bypass branches that skip the final comparison. If regex flags are used, document the exact expected pattern rather than leaving participants to guess character classes such as `[-]`.
- When embedding data in fixed game tables, hash-pinning and reproducible test vectors help analysts distinguish intended content from interpretation errors.
- ASCII/Unicode normalization matters in detection and validation. Ambiguous glyphs should be specified unambiguously in challenge files or validated against multiple equivalent forms.
- Malware analysts can borrow the same discipline: separate extracted data, derived interpretations, and unverified hypotheses, and record the exact tooling and limits of each replay environment.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [assets/hint.png](assets/hint.png) | Challenge hint image: king/pawn case rule |
| [assets/map.png](assets/map.png) | 8×8 chessboard-to-keyboard character map; `H1` is Backspace |
| [attachments/ReallyBadChess_Master_EN.md](attachments/ReallyBadChess_Master_EN.md) | Master investigation and technical handoff, including appendices A–F with raw tables, 40-turn ledger, replay logs, and references |
| [attachments/ReallyBadChess_Writeup_EN.md](attachments/ReallyBadChess_Writeup_EN.md) | Earlier English write-up proposing the capture-based case variant |
| [source/](source/) | Original package, full extracted source tree, and recursively unpacked nested archives; file inventory in [source-manifest.tsv](../source-manifest.tsv) |

The original source folder `ReallyBadChe/` (14 files, including the PGP-encrypted `ReallyBadChess.tar.gz` and the other archives), the complete extracted investigation material, and the recursively unpacked archives are published under [source/](source/). This includes the decrypted tar.gz (140,995 bytes; called `clear.tar.gz` in the analysis), the `ReallyBadChess` ELF binary, decompiler output, thread notes, the reference chess project, and the checklists. The two PNGs and English analysis documents are also included in `assets/` and `attachments/`.

## References

- [Dragon Sector — ASIS CTF Finals 2013 chessboard steganography](https://blog.dragonsector.pl/2013/09/asis-ctf-finals-2013-chessboard-stegano.html)
- [CTFtime write-up 38201](https://ctftime.org/writeup/38201)
- [CTFd documentation — Static flags](https://docs.ctfd.io/docs/flags/static/)
- [CTFd documentation — Regex flags](https://docs.ctfd.io/docs/flags/regex/)
- [W3C PNG specification (Third Edition)](https://www.w3.org/TR/png-3/)
- [GNU binutils — `objdump` documentation](https://sourceware.org/binutils/docs/binutils/objdump.html)
- [`col(1)` — Linux manual page](https://man7.org/linux/man-pages/man1/col.1.html)
- [Chess notation glossary — MindZug](https://mindzug.com/ja/glossary/coordinate-notation)
- [German Chess Federation — chess board course](https://www.schachbund.de/schachkurs-brett.html)
- [Official Dr.Web CTF Iran portal referenced by the investigation](https://ctf-iran.dev.drweb.com/)

## Original Source

- **Original package:** the `ReallyBadChe/` source folder (`ReallyBadChess_Master_EN.md`, `ReallyBadChess_Writeup.md`, `hint.png`, `map.png`, and the archives that expand to the investigation folders).
- **Original language:** `ReallyBadChess_Master_EN.md` is English but consolidates Persian and English source documents (including `ReallyBadChess_Handoff_FA.md`, `ReallyBadChess_Writeup_EN.md`, and `ReallyBadChess_FA.md`); `ReallyBadChess_Writeup.md` is English.
- **Materials used:** both English analysis documents, the two PNG assets, and referenced hash/table values from the master investigation.
- **Editorial note:** This English rewrite preserves the unresolved validation status rather than promoting an unconfirmed candidate to a final flag. Both original English analyses are included unchanged in `attachments/`; binaries, archives, and auxiliary tool/investigation bundles are also published under `source/`.
