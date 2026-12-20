# ReallyBadChess

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering — chess steganography (analytical) |
| Difficulty | Not Specified |

> **Provenance note.** The source package puts this challenge in the Dr.Web CTF 2026 (1405) event window. The official announcements kept in the investigation list two wrappers, `DrWeb{FLAG}` and `DrWeb2024{FLAG}`. Neither wrapper tells us the event year. The category and difficulty come from analysis. See the [event README](../README.md).

> **Status warning.** The move sequence and a 28-byte decoded string can be reproduced well from the supplied files. **We have not confirmed an accepted competition flag.** The detailed investigation in [attachments/ReallyBadChess_Master_EN.md](attachments/ReallyBadChess_Master_EN.md) says that the literal result and the tested wrapped versions were rejected. An earlier write-up proposed a different candidate with normalized letter case, but there is no saved judge acceptance. Both are described below.

## Challenge Description

The handout `ReallyBadChess.tar.gz` is a Linux challenge package. The outside layer is encrypted with GPG (symmetric, AES-256) using the password `drweb`. After decryption we get a normal gzip-compressed tar archive with three files:

| File | Size | SHA-256 |
| --- | ---: | --- |
| `ReallyBadChess` | 88,376 bytes | `f344ef67...` |
| `hint.png` | 44,750 bytes | `8d61bad47cd19ef4ba8b5255ad6d234b535e2deb1412a8cb47cfd61e4eb7cea6` |
| `map.png` | 70,104 bytes | `9cefbc8d50e66906beacc4a17cd68cbd689df495d05cd81d6ce7f5a7c1773c4a` |

The binary is a chess program for x86-64 Linux. It is a PIE (a program that can load at different memory addresses). It stores a fixed sequence of 40 moves. `hint.png` gives rules for the letter case of king and pawn moves. `map.png` maps each square of the 8×8 board to a character in a keyboard-like layout. To solve it, we must reverse the hidden move tables in the binary, replay the game, decode the white player's destination squares through the board map, and apply the Backspace events.

The package does not keep the full challenge text. The investigation notes that the live challenge card listed the archive under `Unix` and showed zero solves when it was checked. That was true only at that time; it is not a claim about now.

## Technical Background

- **A tar archive inside GPG.** The `.tar.gz` extension is misleading for the outside layer. The bytes are OpenPGP symmetric-encrypted data. Decryption with `drweb` gives `clear.tar.gz`, and then a tar archive with three members.
- **Hidden tables in the ELF.** At least five functions matter:
  - `sub_3b42` builds the board and three move tables, each with 40 records in order: the bot's starting squares, encoded white-player records (piece, file, rank), and the bot's destination squares.
  - `sub_913c` creates the first board.
  - `sub_e25e` checks a player's move.
  - `sub_f302` makes the bot's move.
  - `sub_8398` compares the move sequence with the expected one.
- **Encoded ranks.** A white-player record stores a piece letter, a file letter, and a shifted rank character. The source documents give the transform as `encoded_row = ((real_row + 4) % 8) + 1`. The inverse is `real_row = ((encoded_row + 2) % 8) + 1`. In the same way, from the stored ASCII character `c`, `board_rank = ((ord(c) - 0x2e) % 8) + 1`.
- **Board map and case rules.** `map.png` gives a character for each square. `hint.png` says that the king gives uppercase letters and the pawn gives lowercase letters. The `H1` square is `BACKSPACE`. An earlier write-up also uses a rule that depends on captures: if the destination square had a piece before the move, keep the case. If not, flip the case.
- **A fixed bot, not a chess engine.** The bot plays moves from a script. It does not evaluate chess positions. So the whole sequence is deterministic (the same every time) and can be replayed.

## Analysis Overview

### 1. Decrypt and verify the archive

The encrypted input is 141,090 bytes (SHA-256 `8e51714f...`). The decrypted `clear.tar.gz` is 140,995 bytes (SHA-256 `18a37b78...`). After GPG decryption with `drweb`, the tar listing has exactly three normal files and no links. We checked the hashes of the extracted files against the copies in the source package. They match.

### 2. Read the visual hints

[assets/hint.png](assets/hint.png) shows a king shape with the instruction "THE KING DOES FLAG LIKE THIS". It also shows a pawn shape with an instruction about lowercase. So the king gives uppercase and the pawn gives lowercase. [assets/map.png](assets/map.png) is an 8×8 board of keyboard characters. The bottom-right square `H1` is marked `BACKSPACE`.

The source investigation warns that the PNG pixels cannot prove which Unicode dash character the designer wanted at square `F4`. The English write-up treats it as the ASCII hyphen `-`. This unclear glyph is one of the open points.

### 3. Recover the three move tables

Disassembly of the constructor and the move-check functions shows three groups of 40 records, lined up. For each white turn:

1. Read the piece type from the encoded white-player record.
2. Convert the stored rank to the real board rank.
3. Map the destination square through `map.png`.
4. Apply the case rule for the moving piece.
5. If the destination is `H1`, send a Backspace event.

We checked the rank transform and its inverse against all 40 stored records. The full 40-row player-move table and the bot tables are copied in the appendices of [attachments/ReallyBadChess_Master_EN.md](attachments/ReallyBadChess_Master_EN.md) and [attachments/ReallyBadChess_Writeup_EN.md](attachments/ReallyBadChess_Writeup_EN.md).

### 4. Replay the game in a sandbox

In the rebuilt first board, White has a king on `A1` and a pawn on `H1`. Black fills ranks 3–8 in a dense, non-standard pattern. The menu accepts `n` (new game), `m` (move), the source and destination squares on separate lines, and `q` (quit). We made an input file for all 40 white moves and replayed it against the original, unmodified binary. We used a Linux launcher restricted with `libseccomp`, because Bubblewrap and Landlock did not work in this environment.

The recorded run ended with status 0 after about two minutes (the bot waits three seconds per turn). It produced 371,071 bytes of stdout. Static extraction and replay agreed on all 40 turns for both sides. The game ends with a white-win message that contains this open clue:

```text
It was in every soviet ...!
```

The binary has a shortcut branch. It reaches the end-of-game message as soon as the move count and the side match. So the win message alone does not prove that a candidate flag is accepted. The English write-up says that changing only the last white destination from `C3` to `D8` still gave the same white-win message.

### 5. Extract the text and apply Backspace

We read the 40 white destination squares and applied the case rule from the hint. This gives the raw event stream below (`\x08` is one Backspace event):

```text
Dr.\x08wEb{R<\x083e3w\x08@1lY_b+\x08-8\x08D_<[-]'\x08e5S!}
```

The six Backspaces are at turns 4, 11, 16, 24, 27, and 35. They remove the characters `.`, `<`, `w`, `+`, `8`, and `'`. The direct 28-byte text is:

```text
DrwEb{R3e3@1lY_b-D_<[-]e5S!}
```

Its SHA-256 is `3fb3168414a95f993cffc00350fd2e368d0604093c6c2a20225cc7c1d7ca3524`.

The earlier English write-up adds a case flip that depends on captures at this point (keep the case on captures, reverse it on non-captures). It gets:

```text
DrWeb{r3E3@1ly_B-d_<[-]E5s!}
```

The merged master investigation keeps the direct map/hint result as the reproducible output. It records that saved submission logs do not show that the case-normalized variant was accepted. It also records that the earlier English write-up listed `DrWeb{R3e3@1lY_b-D_<[-]e5S!}` as another candidate that was tried.

### 6. Submission history and open questions

The official announcement kept in the package listed the two wrappers `DrWeb{FLAG}` and `DrWeb2024{FLAG}`. The recorded history from participants includes:

| Candidate | Basis | Reported outcome |
| --- | --- | --- |
| `DrwEb{R3e3@1lY_b-D_<[-]e5S!}` | Literal map/hint output | Reported rejected as the original extracted candidate |
| `DrWeb{R3e3@1lY_b-D_<[-]e5S!}` | Official wrapper around the literal body | Rejection reported after correcting the prefix |
| `DrWeb2024{R3e3@1lY_b-D_<[-]e5S!}` | Second official wrapper around the literal body | Explicitly reported submitted and rejected with `Incorrect flag` |
| `DrWeb{R3e3@1lY_b-D_<-e5S!}` | Removing brackets in `[-]` | Rejection reported after the bracket-removal suggestion |
| `DrWeb{r3E3@1ly_B-d_<[-]E5s!}` | Earlier write-up's capture-based case toggle | No saved judge acceptance in the package |

We did not capture the actual submission requests. So this rejection history comes from the participants, not from a saved server request/response log.

## Key Findings

- **Reproducible 28-byte decoded text:** `DrwEb{R3e3@1lY_b-D_<[-]e5S!}` (28 ASCII bytes, no newline; SHA-256 `3fb3168414a95f993cffc00350fd2e368d0604093c6c2a20225cc7c1d7ca3524`)
- **Candidate with normalized case from the earlier English write-up:** `DrWeb{r3E3@1ly_B-d_<[-]E5s!}` — **unconfirmed**
- **Accepted competition flag:** **Unknown / not confirmed** in the available evidence
- **Archive facts:** `ReallyBadChess` 88,376 bytes; `hint.png` 44,750 bytes; `map.png` 70,104 bytes; three-member GPG-protected tar archive
- **Move sequence:** 40 white turns, fixed bot responses, six Backspace events at turns 4, 11, 16, 24, 27, and 35
- **Open questions:** what is the exact accepted flag; is there a second step after the map reading; what does the `"It was in every soviet ...!"` clue mean; which Unicode character was intended at `F4`; is the checker static or a regex; does another archive or card version exist

## Lessons Learned

- A decoding you can reproduce is not the same as an accepted flag. Keep these two claims separate, especially when submission logs are missing.
- A game's "win" message may come from a shortcut branch, so it is weak proof. Real validation needs the actual judge or a local checker you have verified.
- A sandboxed replay with system-call filtering can confirm the move tables without trusting or exposing the host machine. But failed isolation attempts (Bubblewrap, Landlock) must be written down, not hidden.
- A glyph in an image can be unclear. A dash drawn in pixels may be an ASCII hyphen, a Unicode hyphen, a minus sign, or another dash. Changing characters by hand is not a decoding rule you can reproduce.
- Keep the raw intermediate streams (all 40 events, not only the final 28 characters). You need them to test any new idea about case, brackets, or punctuation.
- Do not guess the year wrapper from archive dates or habit. Check the official announcements. Here, both wrappers were announced.

## Defensive Insights

- Do not trust terminal output or a local win banner as proof. The check must compare against an authoritative validator.
- For CTF organizers and software authors: a flag validator should give consistent results that can be checked. It should not have bypass branches that skip the final comparison. If you use regex flags, write down the exact expected pattern. Do not leave players to guess character classes such as `[-]`.
- When you put data in fixed game tables, hash-pinning and test vectors you can reproduce help analysts tell intended content from mistakes in interpretation.
- ASCII/Unicode normalization matters for detection and validation. Challenge files should state unclear glyphs clearly, or the checker should accept several equivalent forms.
- Malware analysts can use the same habit: keep extracted data, your interpretations, and unverified ideas separate. Write down the exact tools and the limits of each replay environment.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [assets/hint.png](assets/hint.png) | Challenge hint image: king/pawn case rule |
| [assets/map.png](assets/map.png) | 8×8 chessboard-to-keyboard character map; `H1` is Backspace |
| [attachments/ReallyBadChess_Master_EN.md](attachments/ReallyBadChess_Master_EN.md) | Master investigation and technical handoff, including appendices A–F with raw tables, 40-turn ledger, replay logs, and references |
| [attachments/ReallyBadChess_Writeup_EN.md](attachments/ReallyBadChess_Writeup_EN.md) | Earlier English write-up proposing the capture-based case variant |
| [source/](source/) | Original package, full extracted source tree, and recursively unpacked nested archives; file inventory in [source-manifest.tsv](../source-manifest.tsv) |

The original source folder `ReallyBadChe/` (14 files, including the PGP-encrypted `ReallyBadChess.tar.gz` and the other archives), all the extracted investigation material, and the unpacked archives are in [source/](source/). This includes the decrypted tar.gz (140,995 bytes, called `clear.tar.gz` in the analysis), the `ReallyBadChess` ELF binary, decompiler output, thread notes, the reference chess project, and the checklists. The two PNGs and the English analysis documents are also in `assets/` and `attachments/`.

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
- **Original language:** `ReallyBadChess_Master_EN.md` is English, but it brings together Persian and English source documents (including `ReallyBadChess_Handoff_FA.md`, `ReallyBadChess_Writeup_EN.md`, and `ReallyBadChess_FA.md`). `ReallyBadChess_Writeup.md` is English.
- **Materials used:** both English analysis documents, the two PNG files, and hash/table values referenced from the master investigation.
- **Editorial note:** This English rewrite keeps the unresolved validation status. It does not promote an unconfirmed candidate to a final flag. Both original English analyses are in `attachments/` unchanged. Binaries, archives, and auxiliary tool/investigation bundles are also in `source/`.
