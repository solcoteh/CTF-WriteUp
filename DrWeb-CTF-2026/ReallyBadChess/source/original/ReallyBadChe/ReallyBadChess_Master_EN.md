# ReallyBadChess — Master Investigation and Technical Handoff

**Master file:** `ReallyBadChess_Master_EN.md`  
**Primary source:** `ReallyBadChess_Handoff_FA.md`  
**Supporting sources:** `ReallyBadChess_Writeup_EN.md` and
`ReallyBadChess_FA.md`  
**Language:** Plain English  
**Status:** The move sequence and the decoded 28-byte text are
reproducible. An accepted competition flag has **not** been confirmed.

------------------------------------------------------------------------

## 1. Executive Summary

The challenge archive contains a Linux chess program and two PNG images.
The program stores a fixed sequence of moves. The images explain how to
turn the white player’s destination squares into text.

The investigation found three groups of 40 records in the executable:

1.  40 bot starting squares;
2.  40 encoded white-player records;
3.  40 bot destination squares.

The white-player records store a piece type, a file letter, and an
encoded rank. The rank can be decoded with a short modulo-8 formula. The
`hint.png` image gives the letter-case rule: king letters are uppercase
and pawn letters are lowercase. The `map.png` image maps each board
square to a character. The `H1` square means Backspace.

Reading the 40 white destinations in order gives 40 text events. Six
events are Backspace actions. Applying them leaves this 28-byte ASCII
string:

``` text
DrwEb{R3e3@1lY_b-D_<[-]e5S!}
```

The static extraction and a replay of the original executable agree on
all 40 turns. The final text also has a recorded SHA-256 hash. These
checks support the decoded text as the output of the supplied files.

That does **not** prove that the competition accepts the string. The
official announcement lists two wrappers, `DrWeb{FLAG}` and
`DrWeb2024{FLAG}`. The English write-up reports that the literal result
and tested wrapped versions were rejected. The actual submission request
bodies were not saved, and no challenge-specific organizer confirmation
is available in the source files.

The final game message says that White wins and includes the clue
`It was in every soviet ...!`. The binary contains a shortcut that ends
the game after the required move count. A separate test reported in the
English write-up changed the final white destination but still received
the same message. The win message is therefore not proof that the
submitted flag is correct, and the Soviet clue remains unresolved.

**Main conclusion:** The current files support the move sequence,
coordinate conversion, map reading, Backspace handling, and 28-byte
decoded text. They do not establish the accepted flag. The next step
should be driven by new evidence, not by changing characters until one
guess is accepted.

## 2. How to Read This Document

This handoff keeps four kinds of statements separate:

- **Reproduced from the supplied data:** a result that can be checked
  from the move tables, formulas, images as transcribed in the source
  reports, or replay log.
- **Reported in the English write-up:** an experiment or observation
  described by the earlier investigator. It is retained with that source
  attribution; it is not presented as a new experiment in this merge.
- **Hypothesis:** a possible explanation that has not been confirmed.
- **Open question:** a point for which the three source documents do not
  provide enough evidence.

The original binary and PNG files were not among the three uploaded
Markdown documents. This handoff therefore preserves and checks the
analysis recorded in those documents, but it does not claim that the
original executable or image pixels were re-run during this document
merge.

## 3. Source Documents and Their Roles

The three uploaded files were read separately before their content was
combined.

| Uploaded source                   |         Size | Lines | Role in this handoff                                                                                                                                                              |
|-----------------------------------|-------------:|------:|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `ReallyBadChess_Handoff_FA(1).md` | 72,107 bytes |   873 | Main source and document structure. It contains the deepest technical analysis, raw data, the main reproducer, and the PNG inspection script.                                     |
| `ReallyBadChess_Writeup_EN(1).md` | 23,495 bytes |   374 | Supporting English investigation. It adds a second extraction script, a full move-history presentation, execution tests, submission history, and some alternative-encoding tests. |
| `ReallyBadChess_FA.md`            | 18,261 bytes |   145 | Supporting Persian analysis. It gives a clear proof standard, research references, archive metadata, a concise alternative-test summary, and a complete move ledger.              |

### 3.1. Source-by-source review

#### A. `ReallyBadChess_Handoff_FA.md` — primary source

| Source lines | Subject                                 | What the section contributes                                                                                                                     |
|--------------|-----------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| 1–48         | Case status, evidence, research scope   | States that the decoded text is reproducible but not accepted; defines what counts as proof; explains the research areas and comparison sources. |
| 49–91        | Archive and file integrity              | Records GPG decryption, archive contents, hashes, packet details, timestamps, and safe extraction commands.                                      |
| 92–118       | PNG instructions                        | Transcribes the hint and full 8×8 character map; explains case and Backspace rules.                                                              |
| 119–171      | ELF reverse engineering                 | Describes the ELF layout, tools, constructor references, table groups, function addresses, and rank conversion.                                  |
| 172–224      | Game replay                             | Gives the replay input, sandbox attempts, successful execution details, history checks, and experiments reported by the English source.          |
| 225–264      | Text extraction and `F4`                | Shows the 40-event stream, six deletions, final bytes and hash, case checks, and a detailed glyph/font comparison for the dash.                  |
| 265–320      | Alternative hypotheses and PNG analysis | Covers affine board transforms, mixed piece streams, bit tests, image chunks, PNG filters, color differences, and low-bit extraction.            |
| 321–351      | Competition status and handoff          | Separates reported rejected submissions from confirmed facts and lists evidence needed to continue.                                              |
| 352–482      | Raw-data appendix                       | Preserves all three 40-record tables, board snapshots, and the complete observed game history.                                                   |
| 483–704      | Main Python reproducer                  | Provides hash-pinned archive reading, move-table extraction, decoding, replay-log checking, and affine-grid testing.                             |
| 705–873      | PNG inspection script                   | Provides the PNG chunk, CRC, filter, palette, pixel, and LSB checks.                                                                             |

This is the controlling source for the structure and technical details
of the Master document. Its raw tables and scripts are retained in the
appendices.

#### B. `ReallyBadChess_Writeup_EN.md` — supporting English source

| Source lines | Subject                         | What is retained                                                                                                                        |
|--------------|---------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| 1–23         | Status and candidate strings    | The locally reproduced text, official wrappers, and explicit report that the latest wrapped candidate was rejected.                     |
| 24–49        | Exact files                     | Archive password, extraction steps, file sizes and hashes, ELF type, build ID, and the reported match with the live challenge download. |
| 50–69        | Image rules                     | Hint text, complete map, square examples, and the warning that the PNG cannot prove the designer’s original Unicode character for `F4`. |
| 70–103       | Move tables and disassembly     | Constructor ranges, 120 references, group roles, and important function addresses.                                                      |
| 104–135      | Coordinate decoding             | Rank formula, inverse input transform, case rule, raw event stream, and key character checks.                                           |
| 136–263      | `reproduce.py`                  | A second extraction method based on `objdump` output, plus replay-input generation and example output.                                  |
| 264–310      | Full replay history             | The 40 observed turns and bot moves, including three blank bot-piece markers in the terminal log.                                       |
| 311–326      | Meaning of the win message      | The reported final-move change test, pawn-to-king rejection tests, and instrumented execution checks.                                   |
| 327–344      | Official format and submissions | Reported challenge-card details, official wrappers, candidate history, regex hypothesis, and lack of captured request bodies.           |
| 345–357      | Other paths checked             | Summary of PNG, board-orientation, bit, keyboard, Backspace, and end-message tests, with scope limits.                                  |
| 358–374      | Handoff and references          | Remaining questions and technical references.                                                                                           |

The most important unique contribution is the simpler `reproduce.py`
script and the detailed explanation of what the local win message does
and does not prove. Experiments described only in this source remain
attributed to the English write-up.

#### C. `ReallyBadChess_FA.md` — supporting Persian source

| Source lines | Subject                                | What is retained                                                                                                                     |
|--------------|----------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| 1–22         | Proof standard and research references | Separates decoded text from accepted flag status and lists chess-steganography, notation, Soviet-magazine, and technical references. |
| 23–35        | Archive identity                       | Repeats file sizes and hashes and adds concise GPG/tar metadata.                                                                     |
| 36–61        | Move-table decoding                    | Explains the ELF, 120 references, rank transform, image rules, and the raw 40-event stream.                                          |
| 62–72        | Independent replay                     | Summarizes the replay result and fixed final message.                                                                                |
| 73–88        | Alternative readings                   | Summarizes coordinate, piece, bit, `F4`, wrapper, and PNG checks.                                                                    |
| 89–99        | Reproduction commands                  | Documents the main reproducer’s command-line options.                                                                                |
| 100–145      | Move ledger                            | Gives all 40 turns in a compact form.                                                                                                |

This file is used as a cross-check and as a source of clear
explanations. Its move ledger agrees with the primary source.

### 3.2. Merge decisions

- Repeated facts are stated once in the main narrative, but the original
  raw data and executable code are kept in the appendices.
- The more complete hash-checking reproducer from the primary source is
  the main script.
- The shorter `reproduce.py` from the English source is kept as an
  alternate method, not silently discarded.
- Experiments that the primary source quotes from the English write-up
  remain marked as reported tests.
- The sources agree on the decoded 28-byte text and its hash. They do
  not provide proof of an accepted flag.
- The `F4` mark is consistently treated as ASCII hyphen `U+002D` for
  reproduction, while the original Unicode code point remains unknown
  from the PNG alone.

## 4. Challenge Scope and Research Background

The English write-up labels the competition as
`Dr.Web CTF 1405 / Dr.Web CTF 2026`. The challenge is called
`ReallyBadChess.tar.gz` and was listed under `Unix`. The challenge
description reportedly said that the chess bot behaved strangely and
supplied the password `drweb`.

The useful technical areas were:

1.  Linux ELF reverse engineering;
2.  extracting fixed move data from a program;
3.  chessboard coordinates and board orientation;
4.  text encoding through square labels;
5.  PNG image structure and possible steganography;
6.  understanding the difference between a local game result and a
    competition flag check.

Searches for the exact challenge name, archive name, Dr.Web, and the
final Soviet phrase did not find a public write-up that proves the
answer for this exact sample. The Russian Dr.Web competition report
discusses reverse-engineering challenges and participant experience, but
the source documents do not say that it reveals this challenge’s
solution. Some results were false matches, including the unrelated chess game by Zach Gage and Puzzmo.

The recorded search queries included: `"ReallyBadChess.tar.gz"`, `"ReallyBadChess" "Dr.Web" шахматы CTF решение`, `"It was in every soviet" "chess"`, `Dr.Web CTF 1405 Unix چالش شطرنج DrWeb2024`, `チェス 棋譜 ステガノグラフィ CTF`, `체스 기보 대수 표기법`, `Schachbrett Koordinaten`, and `coordonnées dans une grille`.

### 4.1. Research sources and why they were used

| Source or topic                                                  | Why it was useful                                                                                                                | Limit of the comparison                                                        |
|------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|
| *Chestega* research paper by Desoky                              | Shows that chess information can be used as a cover for hidden data. It supports checking both move history and board positions. | It does not explain this challenge’s exact encoding.                           |
| ASIS CTF 2013 `Chessboard` write-up                              | Uses a known prefix to help choose a board-reading orientation.                                                                  | It is a method comparison, not evidence for the answer here.                   |
| `Chessbros` write-up                                             | Uses square colour as a bit channel.                                                                                             | The current challenge’s direct square-label reading is a different hypothesis. |
| `A Quiet Game` write-up                                          | Uses parity of destination coordinates.                                                                                          | It motivated bit tests; it did not provide a matching result for this file.    |
| German, French, Japanese, and Korean chess-coordinate references | Helped check file/rank naming, source/destination order, and board-view orientation.                                             | They establish notation conventions, not a hidden key.                         |
| Russian chess-magazine sources, including `Смена` from 1936      | Show that Soviet publications printed chess problems and notation for piece positions.                                           | No exact issue, page, key, or transformation is tied to the challenge.         |
| GNU `readelf` and `objdump` documentation                        | Supports section and instruction inspection.                                                                                     | Tool documentation does not replace checking the exact binary.                 |
| PNG specification                                                | Defines chunks, CRCs, scanline filters, and image data layout.                                                                   | PNG structure checks only cover the tests actually performed.                  |
| `col -b` documentation                                           | Helps compare Backspace deletion with cursor-left and overwrite behaviour.                                                       | The observed event stream itself determines the result.                        |
| CTFd static and regex flag documentation                         | Shows that static and regex flag comparison are separate possible modes.                                                         | The challenge’s actual flag-comparison mode is unknown.                        |

Other references recorded in the source files include a Russian
chess-coordinate article, a Chess-CPP example project, `Flagchecker`,
`Paper Tiger`, the Dr.Web Habr report, the official competition portal,
and the official announcements feed. Full links are listed at the end of
this document.

The primary source reports using GnuPG, GNU Binutils, Python, Pillow,
NumPy, SciPy, and installed fonts. It says `gdb` and `rizin` were not
available in that environment and were not needed for the static
analysis described.

## 5. Archive Decryption and File Integrity

### 5.1. What the archive really is

The `.tar.gz` file is not a plain gzip archive at the outermost layer.
The `file` command identified it as GPG symmetric encrypted data using
AES-256. The password is:

``` text
drweb
```

After GPG decryption, the result is a normal gzip-compressed tar
archive. The reported tar listing contained three ordinary files and no
extra links or unexpected members.

### 5.2. File sizes and SHA-256 values

| File                                      | Size in bytes | SHA-256                                                            |
|-------------------------------------------|--------------:|--------------------------------------------------------------------|
| `ReallyBadChess.tar.gz` — encrypted input |       141,090 | `8e51714f8d3ff41c271e314d3d77f0d6a4698ba40c8ba5e1dd51c403b76aace6` |
| `clear.tar.gz` — decrypted archive        |       140,995 | `18a37b78a18592766251cc9ad0420df71c2da9258f12bfc5746b91cb804bdf86` |
| `ReallyBadChess` — ELF executable         |        88,376 | `f344ef6711a77446d4db81ee101e6b34db016cf84d9745c03ac6116e78b88cde` |
| `hint.png` — king/pawn hint               |        44,750 | `8d61bad47cd19ef4ba8b5255ad6d234b535e2deb1412a8cb47cfd61e4eb7cea6` |
| `map.png` — board character map           |        70,104 | `9cefbc8d50e66906beacc4a17cd68cbd689df495d05cd81d6ce7f5a7c1773c4a` |

The primary source also records the SHA-256 of the English write-up as
`5ebcaa234e5af3f1f73fd56a5f152fb7126561e1675bb972dd6cc105738ef211` for a
23,495-byte copy. The uploaded English file has the same size and
digest.

### 5.3. GPG and tar metadata

The recorded `gpg --list-packets` output showed:

- a version 4 symmetric-key packet;
- AES-256 encryption;
- salted, iterated S2K key derivation;
- an encrypted data packet with MDC protection;
- the literal packet filename `ReallyBadChess.tar.gz_`;
- a raw packet timestamp of `2024-11-17T17:26:52Z`.

The decompressed tar data was reported as 215,040 bytes. The gzip stream
had no extra bytes. The three tar members had these offsets and UTC
timestamps:

| Member           | Data offset in the expanded tar | Timestamp              |
|------------------|--------------------------------:|------------------------|
| `ReallyBadChess` |                         `0x200` | `2024-07-19T13:03:28Z` |
| `hint.png`       |                       `0x15e00` | `2024-07-18T15:51:39Z` |
| `map.png`        |                       `0x21000` | `2024-07-03T11:32:56Z` |

These dates can explain why a 2024 wrapper was worth testing. They do
not prove that `DrWeb2024{...}` is the correct flag. The English
write-up reports that the year-wrapped candidate was rejected.

### 5.4. Safe extraction commands

Run these commands in a fresh Linux working directory. Check the tar
listing before extracting it.

``` bash
work=$(mktemp -d)
mkdir -m 700 "$work/gpg" "$work/assets"
sha256sum ReallyBadChess.tar.gz
file ReallyBadChess.tar.gz
gpg --no-options --homedir "$work/gpg" --batch --no-symkey-cache \
  --pinentry-mode loopback --passphrase-fd 0 \
  --output "$work/clear.tar.gz" --decrypt ReallyBadChess.tar.gz <<'PASSPHRASE'
drweb
PASSPHRASE
tar -tvzf "$work/clear.tar.gz"
tar --no-same-owner --no-same-permissions -xzf "$work/clear.tar.gz" -C "$work/assets"
sha256sum "$work/clear.tar.gz" "$work/assets/ReallyBadChess" \
  "$work/assets/hint.png" "$work/assets/map.png"
```

The main Python reproducer can also read the encrypted archive. It
checks the archive digest, decrypts it in a temporary GPG home, checks
the exact three archive members, and checks each extracted asset digest
before using the executable bytes.

## 6. Reading the Two PNG Images

### 6.1. `hint.png`: the case rule

The image contains these two lines:

``` text
THE KING DOES FLAG LIKE THIS
the pawn does flag like this
```

The tested reading is:

- a king destination produces an uppercase letter;
- a pawn destination produces a lowercase letter;
- digits and punctuation keep the character shown on the map;
- `H1` is a Backspace action.

This rule is used for the white player’s pieces. The program starts
White with a king and a pawn.

### 6.2. `map.png`: the 8×8 character map

The board is read with files `A` to `H` and ranks `8` down to `1`:

``` text
    A  B  C  D  E  F  G  H
8   Q  W  E  R  T  Y  U  I
7   O  P  A  S  D  F  G  H
6   J  K  L  Z  X  C  V  B
5   N  M  1  2  3  4  5  6
4   7  8  9  /  *  -  +  =
3   {  [  }  ]  ;  :  '  "
2   ?  /  .  ,  <  >  #  !
1   @  %  ^  &  `  ~  _  BACKSPACE
```

Examples used in the decode:

- `E7` is `D`;
- `D8` is `R`;
- `C8` is `E`;
- `B8` is `W`;
- `H1` is Backspace;
- `F4` is drawn as a horizontal dash and is transcribed as ASCII `-`;
- `F5` is the digit `4`.

Both slash symbols are kept in the map: `D4` and `B2`. Neither is
reached by the white destination sequence. The map contains digits `1`
through `9`, but no `0`. A direct read of the map therefore cannot
produce the `2024` year digits.

The letters in the map, read across the rows, follow the familiar QWERTY
keyboard order. The `BACKSPACE` label also supports a keyboard-style
reading. These clues do not by themselves explain the final Soviet
phrase.

### 6.3. PNG file structure checks

The source reports these image properties and chunk sequences:

| Image      | Dimensions and mode                    | PNG chunks in order                                                                              |
|------------|----------------------------------------|--------------------------------------------------------------------------------------------------|
| `hint.png` | 800×452, 8-bit RGB, non-interlaced     | `IHDR(13)`, `sRGB(1)`, `gAMA(4)`, `pHYs(9)`, `IDAT(44643)`, `IEND(0)`                            |
| `map.png`  | 999×999, 8-bit palette, non-interlaced | `IHDR(13)`, `sRGB(1)`, `gAMA(4)`, `PLTE(768)`, `pHYs(9)`, `IDAT(64665)`, `IDAT(4540)`, `IEND(0)` |

All recorded chunk CRCs were valid. Neither image had bytes after
`IEND`, and neither decompressed zlib stream had unused trailing data.

For `map.png`:

- all 998,001 pixels were grayscale;
- all 256 palette indices were used;
- the palette contained 256 distinct RGB colours;
- palette indices appeared in first-use order;
- all 999 scanlines used PNG filter 0.

For `hint.png`:

- filter 2 appeared on 305 rows;
- filter 1 appeared on 133 rows;
- filter 0 appeared on 10 rows;
- filter 3 appeared on 4 rows;
- the selected filter was a minimum-score choice among filters 0–3 on
  all 452 rows;
- that minimum was unique on 451 rows;
- when Paeth (filter 4) was also considered, 326 rows had a
  minimum-score match.

The scoring used the sum of absolute residual values with byte
wraparound. This pattern is consistent with an encoder choosing among
filters 0–3. It weakens one possible filter-choice hiding idea, but it
does not rule out every kind of image steganography.

Only 389 pixels in `hint.png` had a channel difference. Every difference
was one unit and all such pixels were inside the king or pawn shapes,
not the hint text. The counts were 263 king pixels and 126 pawn pixels.
The three observed colours were `(252,251,252)`, `(167,166,167)`, and
`(82,81,82)`. This did not produce a readable clue by separating colour
channels.

### 6.4. Low-bit image tests

The PNG script tested the lowest three bit planes in:

- eight image orientations (transpose, horizontal flip, and vertical
  flip combinations);
- eight starting bit offsets;
- big-endian and little-endian bit packing;
- normal and inverted bit values.

For `map.png`, it tested both palette indices and grayscale intensity.
This gave 1,536 readouts. For `hint.png`, it tested red, green, blue,
and red XOR green. This gave 3,072 readouts.

No complete ASCII prefix matching `DrWeb{` or `DrWeb2024{` was found,
even without case sensitivity. This result applies only to the tested
direct low-bit readouts. It does not rule out compressed, chained,
encrypted, or otherwise more complex hidden data.

### 6.5. The `F4` dash and its limits

The white move sequence visits `F4` twice, on turns 25 and 32. The
source image shows a short horizontal mark at `F4`, not the shape of the
digit `4` at `F5`.

The recorded pixel measurements were:

| Square | Visible mark    | Approximate size |
|--------|-----------------|-----------------:|
| `F4`   | horizontal dash |      24×4 pixels |
| `F5`   | digit `4`       |     21×34 pixels |
| `G1`   | underline       |      33×2 pixels |
| `G4`   | plus sign       |     25×28 pixels |

The primary source also compared the glyph against 444 locally installed
fonts, using known map characters as controls. `Nimbus Mono PS Regular`
was the closest match in the tested set. Its reported similarity scores
were:

- `QWERPGLB48`: `0.9817`;
- `7389+*/=`: `0.9734`;
- `{[}]?!@<>;`: `0.9740`.

At the tested 55-pixel render size, the masks for Unicode `U+002D`
(hyphen-minus) and `U+2212` (minus sign) were identical. `U+2013` (en
dash) was close, while `U+2014` (em dash) was wider.

A PNG stores pixels, not the original text character code. The original
source character cannot be proven from the image alone, and the original
font is not known with certainty. For consistent reproduction, all three
source documents use ASCII `-` (`U+002D`). A change to another dash code
point remains unproven.

## 7. Reverse Engineering the ELF Program

### 7.1. File type and layout

The executable is reported as:

- Linux ELF;
- x86-64;
- position-independent executable (PIE);
- dynamically linked;
- stripped, with no full symbol table;
- interpreter `/lib64/ld-linux-x86-64.so.2`;
- Build ID `ff694d791e638df47c63849c4f6a977b89388cac`.

The `.text` section starts at `0x3890`. The `.rodata` section starts at
`0x11000`. In this exact build, the virtual addresses and file offsets
are equal for the relevant sections. This is why the reproducer can use
the `.rodata` address as a file offset. Do not assume that this is true
for another build.

The section table ends at `0x15938`, which is also the reported file
size. The source reports no non-zero bytes in the checked gaps between
sections. A direct search did not find `DrWeb{` or `DrWeb2024{` in ASCII
or UTF-16LE. The readable strings and short coordinate records pointed
toward the move tables.

Useful inspection commands:

``` bash
readelf -W -h -S -n "$work/assets/ReallyBadChess"
objdump -d -M intel --no-show-raw-insn -C "$work/assets/ReallyBadChess" > "$work/chess.asm"
objdump -s -j .rodata "$work/assets/ReallyBadChess" > "$work/rodata.txt"
strings -a -n 3 -t x "$work/assets/ReallyBadChess" > "$work/strings.txt"
```

The English write-up also records the shorter commands:

``` bash
readelf -SW extracted/ReallyBadChess
objdump -d -Mintel --no-show-raw-insn extracted/ReallyBadChess > disassembly.txt
```

### 7.2. The 120 constructor references

The game constructor contains 120 RIP-relative `LEA` references to short
strings in `.rodata`. In this build, the relevant instruction begins
with bytes `48 8d 05`. The target address is calculated as:

``` text
target = instruction_offset + 7 + signed_disp32
```

The target strings are four bytes long: three visible characters
followed by a NUL byte. The accepted record pattern is:

``` text
[piece][file][rank][NUL]
```

where the piece is one of `k`, `p`, `n`, `b`, `r`, or `q`; the file is
`a`–`h` in either case; and the rank is `1`–`8`.

The target range used by the main script is `[0x11088, 0x111e0)`. The
120 references form three groups in constructor instruction order:

| Group  | Instruction range | Records | Unique strings | Meaning                      |
|--------|-------------------|--------:|---------------:|------------------------------|
| 1–40   | `0x3bca`–`0x40d2` |      40 |             38 | Bot origin squares           |
| 41–80  | `0x4115`–`0x461d` |      40 |             30 | Encoded white-player records |
| 81–120 | `0x4660`–`0x4b68` |      40 |             36 | Bot destination squares      |

The constructor order is the move order. Repeated references matter. For
example, `qf8` appears twice in the bot-origin group and `qa7` appears
four times in the bot-destination group. Sorting strings by their
storage address or removing duplicates would damage the sequence.

### 7.3. Important code addresses

These are ELF-relative addresses for this exact build. A running PIE
process also has a load base.

| Address                      | Observed role                                                                                            |
|------------------------------|----------------------------------------------------------------------------------------------------------|
| `0x105fc`                    | Main function. It handles the menu, game loop, and result. Its address is passed to `__libc_start_main`. |
| `0xe25e`                     | Reads player input and starts building a piece/file/rank record.                                         |
| `0xe970`, `0xe9c2`           | Applies the forward rank transform and compares the record with the player table.                        |
| `0x8398`, `0x852e`           | Checks move history and converts a saved rank byte back to a board rank.                                 |
| `0x85a8`–`0x8637`            | Prints the turn counter using text like `***{{{n|40|side}}}***`.                                         |
| `0x864b`–`0x866c`            | Early end-of-game path based on move count and current side.                                             |
| `0xf302`, `0xf391`, `0xf3bd` | Bot move handling; table index bases `0x6` and `0x56` select bot origins and destinations.               |
| `0xf6fb`, `0xfa2b`           | Save and load routines. No direct call from the normal menu path was found.                              |
| `0x106d6`, `0x12268`         | Main function reference and storage location for the fixed white-win message.                            |

The bot’s coordinates are stored as real board ranks. The white player’s
records use the transformed rank described below.

## 8. Decode the White Player Records

### 8.1. Rank conversion

A white-player record has three visible bytes. For example, `ke4` means:

- `k`: king;
- `e`: file E;
- `4`: encoded rank, not the final board rank.

The stored rank is converted to the real board rank with:

``` text
board_rank = ((ord(stored) - 0x2e) % 8) + 1
```

The inverse conversion used when the player enters a move is:

``` text
stored = chr(((ord(entered) - 0x2c) % 8) + 0x31)
```

The file letter does not change. The rank is shifted by three positions
with wraparound.

| Stored rank character | Real board rank |
|----------------------:|----------------:|
|                   `1` |               4 |
|                   `2` |               5 |
|                   `3` |               6 |
|                   `4` |               7 |
|                   `5` |               8 |
|                   `6` |               1 |
|                   `7` |               2 |
|                   `8` |               3 |

Examples:

- `ke4`: ASCII `4` is `0x34`; `0x34 - 0x2e = 6`; adding one gives
  rank 7. The destination is `E7`, which maps to `D`. Since the piece is
  the king, the output is uppercase `D`.
- `pd5`: ASCII `5` is `0x35`; `0x35 - 0x2e = 7`; adding one gives
  rank 8. The destination is `D8`, which maps to `R`. Since the piece is
  a pawn, the output is lowercase `r`.
- `kc7` decodes to `C2`, which maps to `.`.
- `ph6` decodes to `H1`, which is Backspace and removes the previous
  character.

The inverse formula was checked against all 40 records. The forward and
reverse transforms matched all 40 stored records.

### 8.2. Which square produces text?

For each turn:

1.  Read the white-player record.
2.  Convert its stored rank to a real rank.
3.  Use the resulting **destination square** on `map.png`.
4.  Use the piece type to choose letter case: king uppercase, pawn
    lowercase.
5.  Copy digits and punctuation as shown.
6.  If the destination is `H1`, perform Backspace.

The bot’s origin and destination squares are useful for replay
validation and alternative tests. They are not used in the direct
40-character text stream.

## 9. Reconstruct the Game and Verify the Move Sequence

### 9.1. Initial board

The source documents reconstruct the initial board as follows. Uppercase
pieces are White; lowercase pieces are Black; `.` means an empty square.

``` text
     initial
8    qqqqkqqq
7    rrrrrrrr
6    bbbbbbbb
5    nnnnnnnn
4    pppppppp
3    pppppppp
2    ........
1    K......P
```

White starts with a king on `A1` and a pawn on `H1`. The black side
fills ranks 3 through 8 in the pattern shown. This is not a normal chess
starting position.

### 9.2. Replay input

The game uses a simple menu:

- `n` starts a new game;
- `m` begins a move;
- the source square and destination square are entered on separate
  lines;
- `q` quits.

The beginning of the generated input is:

``` text
n
m
a1
e7
m
h1
d8
```

The end contains `m`, `d7`, `c3`, and `q`. For a short interactive check, enter `n`, then `m`, `a1`, `e7`, then `m`, `h1`, `d8`, with one value per line. The full input is generated
from all 40 white moves. The recorded SHA-256 of the input file with LF
line endings is:

``` text
65a99569ecfecc7b203c26a46e2f9cbb3dbbd0ca03f50b0409b9b3dd7babf1f1
```

### 9.3. Replay environment and result

The first isolation attempt used `bwrap --unshare-all`, but creating a
`NETLINK_ROUTE` socket was blocked. A second Bubblewrap attempt using
user and process namespaces failed while mounting `tmpfs`. A Landlock
ABI query returned `ENOSYS`.

The successful replay used a Linux launcher with `libseccomp`. It
restricted network sockets and file-changing system calls before
starting the same binary. The binary bytes were unchanged. The bot’s
three-second pause per turn remained in place, and the replay took about
two minutes.

The recorded run ended with exit code zero, 371,071 bytes of stdout, and
zero bytes of stderr. The transcript SHA-256 was:

``` text
a8198207e7728423559de0a6bba54e839b7c8d1e70a3abccd991461344a5354a
```

Terminal rendering can change transcript bytes. The main validation is
the 40 complete history rows, not a byte-for-byte comparison of every
terminal control sequence. The move history matched the static
extraction for both players on all 40 turns. The counter appeared 40
times for each side. The terminal output also repeated recent moves in a `Last moves` area; the source investigator reduced those repeated entries to one row per turn before comparing the 40-turn history. The counter and final history line were taken from different parts of the output.

A replay command from the primary source is:

``` bash
python3 verify_really_bad_chess.py ReallyBadChess.tar.gz --replay-input "$work/moves.in"
chmod u+x "$work/assets/ReallyBadChess"
(
  cd "$work/assets"
  LANG=C TERM=dumb timeout 165s ./ReallyBadChess < "$work/moves.in" \
    > "$work/game.log" 2> "$work/game.stderr"
)
python3 verify_really_bad_chess.py ReallyBadChess.tar.gz --check-log "$work/game.log"
```

### 9.4. Bot log details

The bot piece marker is blank on turns 7, 14, and 30 in the observed
terminal history. The source explains that the bot reads the piece at
its scripted origin square at runtime. On those turns the origin square
was empty, so the displayed piece marker was blank. The bot’s origin and
destination coordinates still match the fixed tables.

The compact observed log is retained in Appendix C. The full
turn-by-turn interpretation is in Appendix B.

### 9.5. Final board snapshot

The reconstructed final board is:

``` text
     final
8    ........
7    ......r.
6    ........
5    ........
4    b.bbp...
3    n.K..p.p
2    ..nb...P
1    ..nbp...
```

## 10. Extract the Text and Apply Backspace

### 10.1. Raw 40-event stream

Reading the 40 white destinations and applying the hint’s case rule
gives this event stream. Each `\x08` is one Backspace event:

``` text
Dr.\x08wEb{R<\x083e3w\x08@1lY_b+\x08-8\x08D_<[-]'\x08e5S!}
```

The six Backspace events remove these characters:

| Backspace turn | Character removed from | Removed character | Character that later occupies the same output position |
|---------------:|-----------------------:|-------------------|--------------------------------------------------------|
|              4 |                 Turn 3 | `.`               | `w`                                                    |
|             11 |                Turn 10 | `<`               | `3`                                                    |
|             16 |                Turn 15 | `w`               | `@`                                                    |
|             24 |                Turn 23 | `+`               | `-`                                                    |
|             27 |                Turn 26 | `8`               | `D`                                                    |
|             35 |                Turn 34 | `'`               | `e`                                                    |

There are 40 events, including six Backspace controls. There are 34
printable events. Six of those printed characters are erased, leaving 28
output characters.

### 10.2. Backspace versus cursor-left and overwrite

The source also checked a cursor-left model. Under that model, Backspace
moves the cursor one column to the left and the next character
overwrites the previous one. The affected one-based columns contain
these pairs:

``` text
.w   <3   w@   +-   8D   'e
```

Keeping the last character written in each pair gives the same result as
normal Backspace deletion. The first-write-only model gives a different
string:

``` text
Dr.Eb{R<e3w1lY_b+8_<[-]'5S!}
```

That first-write-only string does not match the normal Backspace reading
or the announced prefix pattern. The source cites `col -b` as a
reference for cursor movement and overwrite behaviour.

### 10.3. Final 28-byte result

The result recorded by all three source documents is:

``` text
DrwEb{R3e3@1lY_b-D_<[-]e5S!}
```

The body between the braces is 21 bytes. The full string is 28 ASCII
bytes, without a newline. Its hexadecimal bytes and SHA-256 are:

``` text
hex     44727745627b5233653340316c595f622d445f3c5b2d5d653553217d
SHA-256 3fb3168414a95f993cffc00350fd2e368d0604093c6c2a20225cc7c1d7ca3524
```

### 10.4. Character-level checks

- Turn 5 is a pawn move to `B8`, producing lowercase `w`.
- Turn 6 is a king move to `C8`, producing uppercase `E`.
- Turns 13 and 36 also reach `C8`, but both are pawn moves, so both
  produce lowercase `e`.
- In `@1lY`, the `1` comes from `C5`, lowercase `l` comes from `C6`, and
  uppercase `Y` comes from `F8`.
- Both hyphens come from `F4`, on turns 25 and 32.
- The `4` is at `F5`, not `F4`.
- The three characters `[-]` come from separate destinations: `B3`,
  `F4`, and `D3`.
- The opening brace comes from `A3` on turn 8. The closing brace comes
  from `C3` on turn 40.

These checks make it harder to accidentally change letter case or
confuse the two neighbouring `F4` and `F5` squares.

## 11. Alternative Hypotheses and Tests

The sources tested several other ways to read the data. The results
below are limited to the exact tests described; a failed test does not
prove that every possible encoding is impossible.

### 11.1. Board orientation and affine coordinate transforms

The primary source tested all 98,304 invertible affine coordinate
transforms modulo 8. It used `A1=(0,0)` and accepted a matrix when its
determinant was odd:

``` text
x' = (a*x + b*y + tx) % 8
y' = (c*x + d*y + ty) % 8
(a*d - b*c) % 2 == 1
```

For each transform, six streams were read in both forward and reverse
time order:

1.  white origins;
2.  white destinations;
3.  bot origins;
4.  bot destinations;
5.  interleaved white and bot destinations;
6.  raw stored white coordinates before the rank conversion.

The map was read, Backspace was applied, and the output was checked
against the public prefixes `DRWEB{` and `DRWEB2024{`, ignoring case for
the prefix test.

Only two results matched:

| Stream                                          | Transform                                                        | Case-normalized output         |
|-------------------------------------------------|------------------------------------------------------------------|--------------------------------|
| White destinations, normal turn order           | identity: `a=1, b=0, c=0, d=1, tx=0, ty=0`                       | `DRWEB{R3E3@1LY_B-D_<[-]E5S!}` |
| Raw white stored coordinates, normal turn order | identity with rank translation: `a=1, b=0, c=0, d=1, tx=0, ty=3` | `DRWEB{R3E3@1LY_B-D_<[-]E5S!}` |

The second result is the same rank conversion already used by the
program. It is not a separate source of data. The actual piece-sensitive
case remains `DrwEb{R3e3@1lY_b-D_<[-]e5S!}`.

The map has no `0`, so no purely spatial transform of these labels can
directly create `2024`.

### 11.2. Separate king and pawn orientations

There are 20 king records and 20 pawn records. The source tested all 64
pairs of the eight fixed directions for the king and eight fixed
directions for the pawn. Only the normal direction for both pieces
produced the expected prefix and closing brace.

It also mixed the king’s file with the pawn’s rank and vice versa, with
normal and reversed order for each group. Eight mixed streams were
tested. None produced a matching prefix under the affine test. Directly
interleaving the two event lists did not create a new prefix.

### 11.3. Black moves and source squares

White origins, black origins, and black destinations were read
separately. None of their complete outputs matched either official
prefix. Restricting the black side to king and pawn moves, with case
based on the piece, produced this stream after Backspace:

``` text
?.\x60@?QIA=Z}
```

Here `\x60` is a backtick. Adding those black events between white
events did not produce a valid output.

### 11.4. Moving, copying, or keeping map labels

The source tested models where a square’s label was:

- kept fixed;
- moved from origin to destination;
- copied;
- transferred while clearing the origin.

It also checked whether white destinations were sampled before or after
each side’s move. One copy-label model happened to preserve the prefix,
but its full output became:

``` text
DrwEb{R3e3t1lYpb-Dp<2-k'Te5Q!T
```

It had no closing brace. Keeping the map labels fixed was the only
tested model that preserved the full coherent reading.

### 11.5. Unvisited squares and final occupied squares

Combining origins and destinations for both sides visited 58 of the 64
squares. The six unvisited squares, in rank order, were:

| Square | Map symbol |
|--------|------------|
| `E4`   | `*`        |
| `F3`   | `:`        |
| `H3`   | `"`        |
| `F2`   | `>`        |
| `G2`   | `#`        |
| `F1`   | `~`        |

They did not form a separate output with a competition prefix. The two
final white squares were `C3` and `H2`, mapped to `}` and `!`. These did
not create another independent flag string.

### 11.6. Square colour and coordinate bits

The bit tests used `A1` as zero, separated file and rank parity, and
treated the first move as the most significant bit of each output byte.
Each 40-move stream produced five bytes.

| Stream             | Square colour    | File bit         | Rank bit         |
|--------------------|------------------|------------------|------------------|
| White origins      | `4d 16 48 cb 4b` | `5a 70 c3 b9 69` | `17 66 8b 72 22` |
| White destinations | `34 69 23 26 b4` | `5a a3 15 e3 a6` | `6e ca 36 c5 12` |
| Black origins      | `28 ba fd 2e 61` | `17 30 dc d5 57` | `3f 8a 21 fb 36` |
| Black destinations | `e0 95 54 bd c0` | `20 16 05 e3 ac` | `c0 83 51 5e 6c` |

For white destinations, using `K=1` and `P=0` for piece type produced:

``` text
a5 c5 52 57 2d
```

Reversing the bit meaning produced:

``` text
5a 3a ad a8 d2
```

Another test combined a three-bit file, a three-bit rank, and one
piece-type bit into a seven-bit value. For each of the four
origin/destination streams, in both time directions, all 5,040 bit
permutations were tested. The first known `D` fixed the XOR value. No
permutation produced the case-sensitive prefix `DrWeb`.

### 11.7. Other encodings mentioned in the English source

The English write-up also reports tests of:

- common six-bit packing of square indices;
- selected five-bit teleprinter-style groups;
- Russian keyboard remapping;
- simple combinations with the two hint captions.

No new readable flag or supported second key was reported. The primary
source says that the full details and coverage of these earlier tests
are not available. Some early searches scored only `DRWEB{` or `FLAG{`
and did not include the later-known `DrWeb2024{` wrapper. These earlier
searches should not be called exhaustive.

## 12. What the Local Win Message Actually Proves

The observed end of the replay is:

``` text
Checkmate! White wins the game! (Now you only need to ... It was in every soviet ...!)
```

The binary refers to this fixed message from the main function at
`0x106d6`; the message is stored at `0x12268`.

The branch at `0x864b`–`0x866c` returns through the end-of-game path
when the move count and side meet the required condition. This means the
program can print the white-win message after the move-count path,
without proving that the final destination passed the normal move
comparison.

The English write-up reports an experiment that kept the first 39 turns
unchanged and changed only the last white destination from `C3` to `D8`.
Both runs printed the same white-win message and recorded different last
moves. The primary source rechecked the branch and fixed message, but it
did not independently repeat that modified replay. This distinction is
kept here.

The English write-up also reports two control tests: replacing a pawn
with a king while keeping the destination on turns 5 and 13 caused the
program to reject the move. Those tests support the piece-type
validation and the case rule.

The same English source reports an instrumented replay that skipped the
delay and logged calls to C++ file-stream constructors and `system`. It
says that:

- the instrumented run produced stdout identical to the normal replay;
- no game-data file stream was opened;
- observed shell commands were terminal display helpers;
- an earlier symbol-binding trace was discarded because `BIND_NOW` can
  resolve imports even if the program never calls them.

These are reported execution tests, not a claim that the executable was
re-run during this merge.

**Important:** a local white-win message proves that the game reached
its end path. It does not prove that the website accepted the decoded
text.

## 13. Official Flag Format and Submission History

The official announcement identified two formats:

``` text
DrWeb{FLAG}
DrWeb2024{FLAG}
```

The English source reports that the live challenge card showed
`ReallyBadChess.tar.gz` under `Unix` and displayed zero solves at the
time it was checked. This is a time-specific observation from that
report, not a current status claim. It also reports that the challenge
download matched the supplied archive byte for byte.

The source documents say that announcement 106 gave the two formats,
announcement 107 gave contact details, and announcement 109 contained a
general warning that some challenges could include convincing decoys.
The Persian part of the format announcement reportedly stopped after saying that all flags share a format; the English part of the same announcement feed gave the two exact wrappers. None of those notices gave a challenge-specific answer for
ReallyBadChess. The earlier browser check of the public challenge-list route reportedly returned to the portal home page or a 404, so that observation was not used as proof of the card status.

The recorded candidate history is:

| Candidate                          | Why it was tested                                                           | Reported status                                                      |
|------------------------------------|-----------------------------------------------------------------------------|----------------------------------------------------------------------|
| `DrwEb{R3e3@1lY_b-D_<[-]e5S!}`     | Literal output of the map and hint                                          | Reported rejected as the original extracted candidate.               |
| `DrWeb{R3e3@1lY_b-D_<[-]e5S!}`     | First official wrapper around the same body                                 | Rejection reported after correcting the prefix.                      |
| `DrWeb2024{R3e3@1lY_b-D_<[-]e5S!}` | Second official wrapper around the same body                                | Explicitly reported as submitted and rejected with `Incorrect flag`. |
| `DrWeb{R3e3@1lY_b-D_<-e5S!}`       | Test of treating `[-]` as a regex character class and removing the brackets | Rejection reported after the bracket-removal suggestion.             |
| `DrwEb{R3e3@1lY_b-D_<-e5S!}`       | Same bracket-removal idea with the raw prefix                               | Suggested, but no separate result is recorded for this exact string. |
| `b4D` instead of `b-D`             | Participant’s alternative reading of the dash area                          | A hypothesis only; no evidence of acceptance.                        |

The actual submission request bodies were not captured in the source
investigation. The rejection history is participant-reported evidence,
not a saved server request/response log.

### 13.1. The regex idea

A local Python test showed that if `[-]` is interpreted as a
regular-expression character class, it matches a single hyphen. That
only explains what Python regex does. It does not prove that the
competition uses a regex flag type. The actual comparator configured for
this challenge is unknown.

CTFd documentation distinguishes static flags from regex flags. Without
challenge-specific evidence, neither mode should be assumed.

### 13.2. Prefix and year questions

The direct output starts with `DrwEb`, not `DrWeb`. The difference is
supported by the piece-case rule: turn 5 is a pawn and gives lowercase
`w`; turn 6 is a king and gives uppercase `E`.

The map has no zero. The `2024` digits are not produced by a direct map
read. Archive dates explain why the year wrapper was considered, but do
not prove it. The English source reports that the year-wrapped candidate
was rejected.

## 14. Current Evidence and Open Questions

### 14.1. What is strongly supported by the source files

- The archive digest and the three extracted asset digests are recorded.
- The executable is an x86-64 Linux PIE with the stated Build ID.
- The constructor has three ordered groups of 40 references.
- The white-player rank transform and its inverse agree for all 40
  records.
- The two images provide the map and piece-case/Backspace rules used in
  the decode.
- The raw event stream contains 40 events and six Backspaces.
- The resulting 28-byte ASCII text and its SHA-256 are recorded.
- The static table reconstruction and the normal replay history agree
  for all 40 turns, according to the source report.

### 14.2. What is reported but not independently repeated here

- The live challenge card’s zero-solve count at the time of the earlier
  check.
- The exact byte-for-byte comparison against the live challenge
  attachment.
- The modified final-move replay from `C3` to `D8`.
- The pawn-to-king rejection tests on turns 5 and 13.
- The instrumented replay and file-stream/system-call trace.
- The participant’s exact rejected submissions, because request bodies
  were not saved.

### 14.3. What remains unknown

1.  The exact flag string accepted by the competition judge.
2.  Whether the challenge has a second step after reading the map.
3.  What the phrase `It was in every soviet ...!` refers to.
4.  Whether the clue points to a Soviet publication, keyboard, notation
    system, device, or something else.
5.  Which Unicode dash character the map designer originally intended at
    `F4`.
6.  Whether the flag checker is static or regex for this challenge.
7.  Whether a different challenge-card version or archive exists.

The 1936 Soviet magazine `Смена` is one historical example of a
publication that printed chess problems and piece-position notation. It
is not a proven solution. The sources do not identify an exact issue,
page, key, device, or transformation that connects it to the challenge.

### 14.4. Best next evidence to obtain

- The exact challenge card text and any challenge-specific hint.
- A different archive version, if one exists, with its SHA-256 checked
  before analysis.
- The exact text of a submission and the response from the judge for
  that same attempt. Preserve case, punctuation, spaces, line endings,
  and the exact wrapper.
- A direct organizer answer about the expected flag or the Soviet
  phrase.
- A reproducible rule for any proposed change to `F4`, case, brackets,
  or punctuation. A manual character swap is not enough.

Keep the 40 raw events and all three 40-record tables when testing a new
idea. A theory that depends on a character removed by Backspace cannot
be checked from the final 28-character text alone.

The contact address recorded in the official announcement is
`ctf@drweb.com`.

## 15. Reproduction Guide

### 15.1. Static extraction

With Python 3 and GnuPG installed, run:

``` bash
python3 verify_really_bad_chess.py ReallyBadChess.tar.gz --table
```

This reads the known archive or the extracted ELF, checks the known
hashes, extracts the three tables in constructor order, converts the
white ranks, and prints each turn and its map character.

### 15.2. Coordinate-transform scan

NumPy is required for this option:

``` bash
python3 verify_really_bad_chess.py ReallyBadChess.tar.gz --scan-grid
```

This tests the affine coordinate transforms described in Section 11.1.

### 15.3. Generate replay input and check a game log

``` bash
python3 verify_really_bad_chess.py ReallyBadChess.tar.gz --replay-input moves.in
python3 verify_really_bad_chess.py ReallyBadChess.tar.gz --check-log game.log
```

The replay-input option creates a new file. The check-log option
compares all 40 complete turns with the static table and checks for the
white-win message.

### 15.4. PNG inspection

Python 3, NumPy, and Pillow are required:

``` bash
python3 inspect_really_bad_chess_png.py "$work/assets"
```

This checks PNG signatures, chunk lengths, CRCs, IDAT decompression,
trailing bytes, scanline filters, palette use, selected glyph
dimensions, colour-channel differences, and the tested low-bit readouts.

### 15.5. Alternate `objdump`-based extraction

The English source includes `reproduce.py`. It requires Python 3 and GNU
`objdump`. It reads the ELF, extracts references from disassembly
comments, decodes the white table, and writes a replay input:

``` bash
python3 reproduce.py extracted/ReallyBadChess --replay replay.in
```

This is a shorter alternate route. It does not include the main script’s
archive and asset hash checks. Although it loads all three groups and checks that 120 records were found, the decode itself uses the white-player group; it does not independently validate the bot history. Its replay writer uses `write_text`, while the main script creates a new replay file without overwriting an existing one.
Use the hash-pinned main script as the primary reproducer.

### 15.6. Run the supplied binary

Use an isolated Linux environment with a compatible dynamic loader and
C++ runtime. The bot pauses for about three seconds per turn, so a full
replay takes around two minutes. The English source gives this simple
example:

``` bash
chmod u+x extracted/ReallyBadChess
TERM=dumb timeout 150s ./extracted/ReallyBadChess < replay.in > game.log
rg 'Checkmate|\*{3}\{\{' game.log | tail -6
```

The primary source used a `libseccomp` launcher for its recorded
isolated replay. The exact sandbox implementation may differ by host.

## 16. Complete Raw Data and Appendices

The appendices keep the source data needed for future tests. They are
not shortened to the final decoded string.

### Appendix A. Raw move tables

The three groups below preserve the original constructor order and
repeated records. The first group is bot origins, the second is encoded
white-player records, and the third is bot destinations.

``` text
bot_from
pA3 pC3 qa8 qb8 qc8 qf8 qf8 qh8 qg8 pe3
rb7 rh7 ke8 qa7 qg4 ka1 nh5 nb5 ka2 qd7
nf5 nd5 na5 ba6 bb6 bd6 be6 bf6 bg6 qb1
qa2 qb2 ka1 kh1 ka8 kh8 kc7 kh4 kd6 rf7

white_encoded
ke4 pd5 kc7 ph6 pb5 kc5 ph3 ka8 kd5 ke7
ph6 pe2 pc5 ke2 pb5 kh6 pa6 kc2 pc3 kf5
pg6 ph3 kg1 ph6 pf1 kb1 ph6 ke4 pg6 ke7
kb8 kf1 pd8 pg8 kh6 pc5 kg2 kd4 ph7 kc8

bot_to
pA2 pC2 qd7 qa7 qa7 qa7 qa7 qa1 qg4 pe1
rg1 rb1 ka1 qb1 qb2 ka2 nc1 nc2 ka1 qa2
nc3 nb3 na3 bd4 bd3 bd2 bd1 bc4 ba4 qa8
qh8 qh1 kh1 ka8 kh8 kc7 kh4 kd6 kc3 rg7
```

### Appendix B. Full 40-turn ledger

Each move is shown as `piece + source + destination`. The map result is
the text event for that turn. `[space]` in the bot column means that the
terminal log printed a blank piece marker.

| Turn | Stored white record | White move | Map result            | Bot move in observed log |
|-----:|---------------------|------------|-----------------------|--------------------------|
|    1 | `ke4`               | `KA1-E7`   | `D`                   | `pA3-A2`                 |
|    2 | `pd5`               | `PH1-D8`   | `r`                   | `pC3-C2`                 |
|    3 | `kc7`               | `KE7-C2`   | `.`                   | `qA8-D7`                 |
|    4 | `ph6`               | `PD8-H1`   | Backspace removes `.` | `qB8-A7`                 |
|    5 | `pb5`               | `PH1-B8`   | `w`                   | `qC8-A7`                 |
|    6 | `kc5`               | `KC2-C8`   | `E`                   | `qF8-A7`                 |
|    7 | `ph3`               | `PB8-H6`   | `b`                   | `[space] F8-A7`          |
|    8 | `ka8`               | `KC8-A3`   | `{`                   | `qH8-A1`                 |
|    9 | `kd5`               | `KA3-D8`   | `R`                   | `qG8-G4`                 |
|   10 | `ke7`               | `KD8-E2`   | `<`                   | `pE3-E1`                 |
|   11 | `ph6`               | `PH6-H1`   | Backspace removes `<` | `rB7-G1`                 |
|   12 | `pe2`               | `PH1-E5`   | `3`                   | `rH7-B1`                 |
|   13 | `pc5`               | `PE5-C8`   | `e`                   | `kE8-A1`                 |
|   14 | `ke2`               | `KE2-E5`   | `3`                   | `[space] A7-B1`          |
|   15 | `pb5`               | `PC8-B8`   | `w`                   | `qG4-B2`                 |
|   16 | `kh6`               | `KE5-H1`   | Backspace removes `w` | `kA1-A2`                 |
|   17 | `pa6`               | `PB8-A1`   | `@`                   | `nH5-C1`                 |
|   18 | `kc2`               | `KH1-C5`   | `1`                   | `nB5-C2`                 |
|   19 | `pc3`               | `PA1-C6`   | `l`                   | `kA2-A1`                 |
|   20 | `kf5`               | `KC5-F8`   | `Y`                   | `qD7-A2`                 |
|   21 | `pg6`               | `PC6-G1`   | `_`                   | `nF5-C3`                 |
|   22 | `ph3`               | `PG1-H6`   | `b`                   | `nD5-B3`                 |
|   23 | `kg1`               | `KF8-G4`   | `+`                   | `nA5-A3`                 |
|   24 | `ph6`               | `PH6-H1`   | Backspace removes `+` | `bA6-D4`                 |
|   25 | `pf1`               | `PH1-F4`   | `-`                   | `bB6-D3`                 |
|   26 | `kb1`               | `KG4-B4`   | `8`                   | `bD6-D2`                 |
|   27 | `ph6`               | `PF4-H1`   | Backspace removes `8` | `bE6-D1`                 |
|   28 | `ke4`               | `KB4-E7`   | `D`                   | `bF6-C4`                 |
|   29 | `pg6`               | `PH1-G1`   | `_`                   | `bG6-A4`                 |
|   30 | `ke7`               | `KE7-E2`   | `<`                   | `[space] B1-A8`          |
|   31 | `kb8`               | `KE2-B3`   | `[`                   | `qA2-H8`                 |
|   32 | `kf1`               | `KB3-F4`   | `-`                   | `qB2-H1`                 |
|   33 | `pd8`               | `PG1-D3`   | `]`                   | `kA1-H1`                 |
|   34 | `pg8`               | `PD3-G3`   | `'`                   | `kH1-A8`                 |
|   35 | `kh6`               | `KF4-H1`   | Backspace removes `'` | `kA8-H8`                 |
|   36 | `pc5`               | `PG3-C8`   | `e`                   | `kH8-C7`                 |
|   37 | `kg2`               | `KH1-G5`   | `5`                   | `kC7-H4`                 |
|   38 | `kd4`               | `KG5-D7`   | `S`                   | `kH4-D6`                 |
|   39 | `ph7`               | `PC8-H2`   | `!`                   | `kD6-C3`                 |
|   40 | `kc8`               | `KD7-C3`   | `}`                   | `rF7-G7`                 |

### Appendix C. Compact observed replay log

The following is the compact log recorded in the primary source. The
blank bot-piece marker on turns 7, 14, and 30 is intentional and matches
the observed output.

``` text
 1 ..... KA1-E7 | pA3-A2
 2 ..... PH1-D8 | pC3-C2
 3 ..... KE7-C2 | qA8-D7
 4 ..... PD8-H1 | qB8-A7
 5 ..... PH1-B8 | qC8-A7
 6 ..... KC2-C8 | qF8-A7
 7 ..... PB8-H6 |  F8-A7
 8 ..... KC8-A3 | qH8-A1
 9 ..... KA3-D8 | qG8-G4
10 ..... KD8-E2 | pE3-E1
11 ..... PH6-H1 | rB7-G1
12 ..... PH1-E5 | rH7-B1
13 ..... PE5-C8 | kE8-A1
14 ..... KE2-E5 |  A7-B1
15 ..... PC8-B8 | qG4-B2
16 ..... KE5-H1 | kA1-A2
17 ..... PB8-A1 | nH5-C1
18 ..... KH1-C5 | nB5-C2
19 ..... PA1-C6 | kA2-A1
20 ..... KC5-F8 | qD7-A2
21 ..... PC6-G1 | nF5-C3
22 ..... PG1-H6 | nD5-B3
23 ..... KF8-G4 | nA5-A3
24 ..... PH6-H1 | bA6-D4
25 ..... PH1-F4 | bB6-D3
26 ..... KG4-B4 | bD6-D2
27 ..... PF4-H1 | bE6-D1
28 ..... KB4-E7 | bF6-C4
29 ..... PH1-G1 | bG6-A4
30 ..... KE7-E2 |  B1-A8
31 ..... KE2-B3 | qA2-H8
32 ..... KB3-F4 | qB2-H1
33 ..... PG1-D3 | kA1-H1
34 ..... PD3-G3 | kH1-A8
35 ..... KF4-H1 | kA8-H8
36 ..... PG3-C8 | kH8-C7
37 ..... KH1-G5 | kC7-H4
38 ..... KG5-D7 | kH4-D6
39 ..... PC8-H2 | kD6-C3
40 ..... KD7-C3 | rF7-G7
Checkmate! White wins the game! (Now you only need to ... It was in every soviet ...!)
```

### Appendix D. Main hash-pinned reproducer

Save this as `verify_really_bad_chess.py`. It requires Python 3. GnuPG
is needed when the input is the encrypted archive. NumPy is needed only
for `--scan-grid`. The script reads the supplied archive or ELF, checks
the known digests, extracts the three tables, converts the player ranks,
prints the text, can generate replay input, and can check a replay log.

``` python
#!/usr/bin/env python3
"""Read the attached ReallyBadChess archive or ELF and reproduce its chessboard text."""

import argparse
import hashlib
import io
import itertools
from pathlib import Path
import re
import struct
import subprocess
import sys
import tarfile
import tempfile


ARCHIVE_SHA256 = '8e51714f8d3ff41c271e314d3d77f0d6a4698ba40c8ba5e1dd51c403b76aace6'
ASSET_DIGESTS = {
    'ReallyBadChess': 'f344ef6711a77446d4db81ee101e6b34db016cf84d9745c03ac6116e78b88cde',
    'map.png': '9cefbc8d50e66906beacc4a17cd68cbd689df495d05cd81d6ce7f5a7c1773c4a',
    'hint.png': '8d61bad47cd19ef4ba8b5255ad6d234b535e2deb1412a8cb47cfd61e4eb7cea6',
}
# Transcribed from map.png, rank 8 to 1, file A to H. F4 is transcribed as ASCII '-'.
MAP = ('QWERTYUI', 'OPASDFGH', 'JKLZXCVB', 'NM123456', '789/*-+=',
       "{[}];:'\"", '?/.,<>#!', '@%^&`~_\b')
LOG_ROW = re.compile(r'^ *(\d+) \.{5} ([KP])([A-H][1-8])-([A-H][1-8]) \| [ kqrbnp]([A-H][1-8])-([A-H][1-8])[ \t]*$', re.MULTILINE)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read_binary(path):
    data = path.read_bytes()
    fingerprint = digest(data)
    if fingerprint == ASSET_DIGESTS['ReallyBadChess']:
        return data
    if fingerprint != ARCHIVE_SHA256:
        raise ValueError(f'Unrecognized input SHA-256: {fingerprint}')
    with tempfile.TemporaryDirectory() as gpg_home:
        decrypted = subprocess.run(
            ['gpg', '--no-options', '--homedir', gpg_home, '--batch', '--no-symkey-cache',
             '--pinentry-mode', 'loopback', '--passphrase-fd', '0', '--decrypt', str(path.resolve())],
            input=b'drweb\n', capture_output=True, check=True,
        ).stdout
    assets = {}
    with tarfile.open(fileobj=io.BytesIO(decrypted), mode='r:gz') as archive:
        for member in archive:
            if member.name not in ASSET_DIGESTS or not member.isfile() or member.name in assets:
                raise ValueError('Unexpected archive member')
            assets[member.name] = archive.extractfile(member).read()
    if {name: digest(raw) for name, raw in assets.items()} != ASSET_DIGESTS:
        raise ValueError('Archive manifest differs from the analyzed sample')
    return assets['ReallyBadChess']


def move_tables(binary):
    # In this pinned ELF, .text and .rodata virtual addresses equal their file offsets.
    # Read each RIP-relative LEA from the constructor in its original instruction order.
    edges = (0x3bca, 0x4115, 0x4660, 0x4b70)
    tables = []
    for start, end in zip(edges, edges[1:]):
        records = []
        for address in range(start, end):
            if binary[address:address+3] != b'\x48\x8d\x05':
                continue
            displacement, = struct.unpack_from('<i', binary, address + 3)
            target = address + 7 + displacement
            if not 0x11088 <= target < 0x111e0:
                continue
            value = binary[target:target+4]
            if re.fullmatch(rb'[kpnbrq][a-hA-H][1-8]\x00', value):
                records.append(value[:3].decode('ascii'))
        if len(records) != 40:
            raise ValueError(f'At {start:#x} expected 40 references, found {len(records)}')
        tables.append(records)
    return tables


def symbol(piece, square):
    file, rank = square
    label = MAP[8-int(rank)][ord(file)-ord('a')]
    return label if piece == 'K' else label.lower()


def events_to_text(events):
    output, erased = [], []
    for value in events:
        if value == '\b':
            if not output:
                raise ValueError('Backspace at the start of the actual line')
            erased.append(output.pop())
        else:
            output.append(value)
    return ''.join(output), ''.join(erased)


def turns_from_tables(tables):
    bot_from, player, bot_to = tables
    positions = {'K': 'a1', 'P': 'h1'}
    turns = []
    for left, record, right in zip(bot_from, player, bot_to):
        piece, col, encoded = record
        piece = piece.upper()
        rank = (ord(encoded) - 0x2e) % 8 + 1
        if chr((ord(str(rank)) - 0x2c) % 8 + 0x31) != encoded:
            raise ValueError(f'Rank failed the forward check for {record}')
        square = col + str(rank)
        turns.append((record, piece, positions[piece], square, left[1:].lower(), right[1:].lower()))
        positions[piece] = square
    return turns


def check_replay(path, turns):
    log = path.read_text(encoding='utf-8', errors='replace')
    observed = {}
    for n, piece, start, end, bot_start, bot_end in LOG_ROW.findall(log):
        row = (piece, start.lower(), end.lower(), bot_start.lower(), bot_end.lower())
        if observed.setdefault(int(n), row) != row:
            raise ValueError(f'Inconsistent replay history at turn {n}')
    expected = {n: turn[1:] for n, turn in enumerate(turns, 1)}
    if observed != expected or 'Checkmate! White wins the game!' not in log:
        raise ValueError('Replay does not contain the expected 40 full turns and win message')
    line, _ = events_to_text(symbol(observed[i][0], observed[i][2]) for i in sorted(observed))
    print(f'Replay history: {len(observed)} complete turns. Text read from log: {line}')


def scan_grid(turns):
    """Check affine coordinate systems modulo 8, including all flips and translations."""
    try:
        import numpy as np
    except ImportError as exc:
        raise ValueError('--scan-grid requires NumPy') from exc
    matrices = np.array([(a,b,c,d,tx,ty) for a,b,c,d in itertools.product(range(8),repeat=4)
                         if (a*d-b*c)%2 for tx,ty in itertools.product(range(8),repeat=2)], dtype='int16')
    a,b,c,d,tx,ty = matrices.T
    labels = np.frombuffer(''.join(reversed(MAP)).encode('ascii'), dtype='uint8')
    sources = {key: [t[i] for t in turns] for key,i in
               [('white origins',2),('white destinations',3),('bot origins',4),('bot destinations',5)]}
    sources['both destinations (white then bot)'] = [s for t in turns for s in (t[3],t[5])]
    sources['stored white coordinates'] = [t[0][1:] for t in turns]
    indexes = np.arange(len(matrices))
    print(f'Grid search: {len(matrices)} transforms per stream per direction. Case-insensitive prefixes.')
    for name, squares in sources.items():
        for direction, ordered in [('forward', squares), ('reverse', list(reversed(squares)))]:
            stack = np.zeros((len(matrices),len(ordered)),dtype='uint8')
            depths = np.zeros(len(matrices),dtype='int16')
            for col, rank in ordered:
                x,y = ord(col)-97,int(rank)-1
                codes = labels[8*((c*x+d*y+ty)%8) + ((a*x+b*y+tx)%8)]
                keep = codes != 8
                stack[indexes[keep],depths[keep]] = codes[keep]
                depths = np.where(keep,depths+1,np.maximum(0,depths-1))
            matches = []
            for prefix in (b'DRWEB{', b'DRWEB2024{'):
                ends = len(prefix)
                valid = (depths>ends) & (stack[:,:ends]==np.frombuffer(prefix,dtype='uint8')).all(axis=1)
                for i in np.flatnonzero(valid):
                    matches.append((matrices[i].tolist(),bytes(stack[i,:depths[i]]).decode('ascii')))
            print(name, direction, matches)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path, help='Original encrypted archive or its extracted ELF')
    parser.add_argument('--table', action='store_true', help='Print each turn and the key it types')
    parser.add_argument('--scan-grid', action='store_true', help='Test affine grid alternatives (requires NumPy)')
    parser.add_argument('--check-log', type=Path, help='Compare a normal game transcript to the static result')
    parser.add_argument('--replay-input', type=Path, help='Write ordinary moves for a local game replay')
    args = parser.parse_args()
    turns = turns_from_tables(move_tables(read_binary(args.input)))
    events = [symbol(t[1],t[3]) for t in turns]
    text, erased = events_to_text(events)
    if args.table:
        print('Turn Record   White       Bot      Key')
        for n, ((record,piece,src,dst,bs,bd),key) in enumerate(zip(turns,events),1):
            print(f'{n:>4} {record:6} {piece}{src}-{dst}     {bs}-{bd}    {key!r}')
    print(f'Events ({len(events)}): {ascii("".join(events))}')
    print(f'Erased ({len(erased)}): {ascii(erased)}')
    print(text)
    print(f'ASCII bytes: {len(text.encode("ascii"))}, SHA-256 without newline: {digest(text.encode("ascii"))}')
    if args.check_log:
        check_replay(args.check_log, turns)
    if args.scan_grid:
        scan_grid(turns)
    if args.replay_input:
        commands = ['n']
        for _, _, start, end, _, _ in turns:
            commands.extend(('m',start,end))
        commands.append('q')
        with args.replay_input.open('x',encoding='ascii') as out:
            out.write('\n'.join(commands)+'\n')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
```

### Appendix E. PNG inspection script

Save this as `inspect_really_bad_chess_png.py`. It requires Python 3,
NumPy, and Pillow.

``` python
#!/usr/bin/env python3
"""Check the two PNG files from the ReallyBadChess archive."""

from collections import Counter
import itertools
from pathlib import Path
import re
import struct
import sys
import zlib

import numpy as np
from PIL import Image


PREFIX = re.compile(rb'DrWeb(?:2024)?\{', re.IGNORECASE)
PNG_SIGNATURE = bytes.fromhex('89504e470d0a1a0a')


def read_chunks(path):
    data = path.read_bytes()
    if data[:8] != PNG_SIGNATURE:
        raise ValueError(f'{path} does not have a PNG signature')
    offset = 8
    compressed = []
    chunks = []
    while offset + 12 <= len(data):
        length, kind = struct.unpack_from('>I4s', data, offset)
        start = offset + 8
        end = start + length
        if end + 4 > len(data):
            raise ValueError(f'Truncated {kind!r}')
        payload = data[start:end]
        crc, = struct.unpack_from('>I', data, end)
        if zlib.crc32(kind + payload) != crc:
            raise ValueError(f'Bad CRC for {kind!r}')
        chunks.append((kind.decode('ascii'), length))
        if kind == b'IDAT':
            compressed.append(payload)
        offset = end + 4
        if kind == b'IEND':
            break
    if not chunks or chunks[-1][0] != 'IEND':
        raise ValueError('Missing IEND')
    inflater = zlib.decompressobj()
    filtered = inflater.decompress(b''.join(compressed)) + inflater.flush()
    if not inflater.eof:
        raise ValueError('Incomplete zlib stream')
    print('chunks (all CRCs valid):', chunks)
    print('trailing PNG/zlib bytes:', len(data) - offset, len(inflater.unused_data))
    return filtered


def filter_summary(pixels, filtered):
    height, width = pixels.shape[:2]
    stride = 1 if pixels.ndim == 2 else pixels.shape[2]
    values = pixels.astype(np.int16).reshape(height, width * stride)
    scanlines = np.frombuffer(filtered, dtype=np.uint8).reshape(height, width * stride + 1)
    observed = scanlines[:, 0]
    print('scanline filters:', dict(sorted(Counter(int(value) for value in observed).items())))

    left = np.zeros_like(values)
    above = np.zeros_like(values)
    upper_left = np.zeros_like(values)
    left[:, stride:] = values[:, :-stride]
    above[1:, :] = values[:-1, :]
    upper_left[1:, stride:] = values[:-1, :-stride]
    predictor = left + above - upper_left
    left_distance = np.abs(predictor - left)
    above_distance = np.abs(predictor - above)
    diagonal_distance = np.abs(predictor - upper_left)
    paeth = np.where(
        (left_distance <= above_distance) & (left_distance <= diagonal_distance),
        left,
        np.where(above_distance <= diagonal_distance, above, upper_left),
    )
    scores = []
    for number, reference in enumerate((0, left, above, (left + above) // 2, paeth)):
        residual = (values - reference) % 256
        selected = observed == number
        if not np.array_equal(residual[selected], scanlines[selected, 1:]):
            raise ValueError(f'Row bytes mismatch for filter {number}')
        scores.append(np.minimum(residual, 256 - residual).sum(axis=1))

    scores = np.asarray(scores).T
    chosen = scores[np.arange(height), observed]
    for count in (4, 5):
        minimum = scores[:, :count].min(axis=1)
        at_minimum = chosen == minimum
        unique = (scores[:, :count] == minimum[:, None]).sum(axis=1) == 1
        print(f'filters 0 through {count - 1}: {at_minimum.sum()}/{height} at minimum, '
              f'{(at_minimum & unique).sum()} unique')


def lsb_prefixes(channels):
    attempts = 0
    matches = []
    for channel, values in channels.items():
        for bit in range(3):
            plane = (values >> bit) & 1
            for transpose, flip_columns, flip_rows in itertools.product((False, True), repeat=3):
                oriented = plane.T if transpose else plane
                if flip_columns:
                    oriented = oriented[:, ::-1]
                if flip_rows:
                    oriented = oriented[::-1, :]
                bits = oriented.ravel()
                for skip, order in itertools.product(range(8), ('big', 'little')):
                    packed = np.packbits(bits[skip:], bitorder=order)
                    for inverted in (False, True):
                        candidate = np.bitwise_not(packed) if inverted else packed
                        attempts += 1
                        found = PREFIX.search(candidate.tobytes())
                        if found is not None:
                            matches.append((channel, bit, transpose, flip_columns, flip_rows,
                                            skip, order, inverted, found.start(), found.group()))
    print('LSB readouts:', attempts, 'prefix matches:', matches)


def inspect(path):
    print(path.name)
    filtered = read_chunks(path)
    with Image.open(path) as image:
        pixels = np.asarray(image)
        rgb = np.asarray(image.convert('RGB'))
        chroma = np.ptp(rgb, axis=2)
        print('size and mode:', image.size, image.mode)
        print('color difference counts:', sorted(Counter(int(x) for x in chroma.ravel()).items()))
        filter_summary(pixels, filtered)
        if image.mode == 'P':
            indices, first = np.unique(pixels, return_index=True)
            palette = np.asarray(image.getpalette()).reshape(-1, 3)
            print('distinct indices/colors:', len(indices), len(np.unique(palette[indices], axis=0)))
            print('palette in first-use order:', np.array_equal(indices[np.argsort(first)], indices))
            gray = np.asarray(image.convert('L'))
            for square in ('f4', 'f5', 'g1', 'g4'):
                col, row = ord(square[0]) - ord('a'), 8 - int(square[1])
                top, left = 92 + row * 102, 93 + col * 102
                cell = gray[top+9:top+99, left+9:left+99]
                ink = cell < 120 if (row + col) % 2 == 0 else cell > 135
                yy, xx = np.where(ink)
                print(square.upper(), f'{np.ptp(xx)+1}x{np.ptp(yy)+1}')
            lsb_prefixes({'index': pixels, 'gray': gray})
        elif image.mode == 'RGB':
            print('non-gray colors:', Counter(map(tuple, rgb[chroma != 0].tolist())))
            print('non-gray pixels in the king/pawn/text regions:',
                  np.count_nonzero(chroma[:265, :151]),
                  np.count_nonzero(chroma[267:, :151]),
                  np.count_nonzero(chroma[:, 151:]))
            red, green, blue = (pixels[:, :, i] for i in range(3))
            lsb_prefixes({'red': red, 'green': green, 'blue': blue, 'red_xor_green': red ^ green})
        else:
            raise ValueError(f'Unexpected mode {image.mode}')


if __name__ == '__main__':
    directory = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('.')
    for name in ('hint.png', 'map.png'):
        inspect(directory / name)
```

### Appendix F. Alternate `objdump` reproducer from the English write-up

Save this as `reproduce.py`. It requires Python 3 and GNU `objdump`. It
is kept as a second extraction path for comparison with the hash-pinned
main script.

``` python
import argparse
import re
import subprocess
from pathlib import Path


MAP = (
    'QWERTYUI',
    'OPASDFGH',
    'JKLZXCVB',
    'NM123456',
    '789/*-+=',
    "{[}];:'\"",
    '?/.,<>#!',
    '@%^&`~_\b',
)


def load_tables(binary: Path) -> tuple[list[str], list[str], list[str]]:
    data = binary.read_bytes()
    disassembly = subprocess.check_output(
        [
            'objdump', '-d', '-Mintel',
            '--start-address=0x3bca', '--stop-address=0x4b70',
            str(binary),
        ],
        text=True,
    )
    records = []
    for match in re.finditer(r'#\s+([0-9a-f]+)\b', disassembly):
        address = int(match[1], 16)
        if not 0x11080 <= address < 0x111e0:
            continue
        record = data[address:address + 4]
        if re.fullmatch(rb'[a-z][a-hA-H][1-8]\0', record):
            records.append(record[:3].decode('ascii'))

    if len(records) != 120:
        raise ValueError(f'Expected 120 move references, found {len(records)}')

    bot_origins, player, bot_destinations = (
        records[:40], records[40:80], records[80:],
    )
    if any(record[0] not in 'kp' for record in player):
        raise ValueError('The middle table must contain only king and pawn records')
    return bot_origins, player, bot_destinations


def decode(player: list[str]) -> tuple[str, str, str, list[str]]:
    positions = {'k': 'a1', 'p': 'h1'}
    replay = ['n']
    key_stream = []
    final = []
    deleted = []

    for piece, column, encoded_rank in player:
        rank = (ord(encoded_rank) - 0x2e) % 8 + 1
        destination = f'{column}{rank}'
        replay.extend(('m', positions[piece], destination))
        positions[piece] = destination

        character = MAP[8 - rank][ord(column) - ord('a')]
        if piece == 'p':
            character = character.lower()
        key_stream.append(character)

        if character == '\b':
            if not final:
                raise ValueError('Backspace appeared before any output')
            deleted.append(final.pop())
        else:
            final.append(character)

    replay.append('q')
    return ''.join(key_stream), ''.join(deleted), ''.join(final), replay


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('binary', type=Path)
    parser.add_argument('--replay', type=Path, default=Path('replay.in'))
    args = parser.parse_args()

    bot_origins, player, bot_destinations = load_tables(args.binary)
    raw, deleted, decoded, replay = decode(player)
    args.replay.write_text('\n'.join(replay) + '\n', encoding='ascii')

    print(f'Table sizes = {len(bot_origins)}, {len(player)}, {len(bot_destinations)}')
    print(f'Raw events = {raw!r}')
    print(f'Deleted characters = {deleted!r}')
    print(f'Decoded text = {decoded}')
    print(f'Replay input = {args.replay}')


if __name__ == '__main__':
    main()
```

## 17. Technical References

The following references were listed in the three source documents. They
are kept as research leads, not as proof that any one of them contains
the answer.

### Chess, notation, and steganography

- Chestega research paper by Desoky: https://doi.org/10.1002/sec.99
- ASIS CTF 2013 Chessboard write-up:
  https://blog.dragonsector.pl/2013/09/asis-ctf-finals-2013-chessboard-stegano.html
- Chessbros write-up: https://ctftime.org/writeup/38201
- A Quiet Game write-up:
  https://stanley1106.dev/blog/is1ab-ctf-2026/#a-quiet-game
- Russian chess coding article:
  https://inf.1sept.ru/view_article.php?ID=200900407
- German Chess Federation chess course:
  https://www.schachbund.de/schachkurs-brett.html
- French grid coordinates reference:
  https://www.dcode.fr/coordonnees-grille
- Japanese coordinate notation:
  https://mindzug.com/ja/glossary/coordinate-notation
- Korean chess notation document, page 220:
  https://www.korean.go.kr/common/download.do?c_file_name=c0357646-a57a-40a0-b5e7-b48723a1e5f7.pdf&file_path=etcData&o_file_name=%EC%8A%A4%ED%8E%98%EC%9D%B8+%EC%A0%90%EC%9E%90+%EA%B7%9C%EC%A0%95.pdf#page=220
- Soviet magazine `Смена`, 1936, page 29:
  https://smena-online.ru/sites/default/files/04\_-\_1936.pdf#page=29
- Soviet chess magazine list: https://sovchess.ru/zhurnaly/
- Dr.Web 2024 competition report on Habr:
  https://habr.com/ru/companies/drweb/news/866308/
- Chess-CPP example project: https://github.com/isaacrzlas/Chess-CPP

### Binary, image, terminal, and flag-checking references

- GNU Binutils `objdump`:
  https://sourceware.org/binutils/docs/binutils/objdump.html
- PNG specification: https://www.w3.org/TR/png-3/
- `col` manual page: https://man7.org/linux/man-pages/man1/col.1.html
- CTFd static flags: https://docs.ctfd.io/docs/flags/static/
- CTFd regex flags: https://docs.ctfd.io/docs/flags/regex/
- CTFd API documentation: https://docs.ctfd.io/docs/api/redoc/
- Flagchecker write-up:
  https://happycppd.github.io/NxTWebsite/writeups/flagchecker.html
- Paper Tiger write-up:
  https://github.com/umair-aziz025/CTF_WRITEUPS/blob/main/Zero%20Trace%20CTF%202026/Reverse%20Engineering/Paper_Tiger_Writeup.md

### Official competition pages

- Dr.Web CTF portal: https://ctf-iran.dev.drweb.com/
- Official announcements feed:
  https://ctf-iran.dev.drweb.com/api/v1/notifications
- Organizer contact recorded in the announcement: `ctf@drweb.com`

------------------------------------------------------------------------

## Final Status

The strongest result supported by the three source documents is the
reproducible 28-byte output:

``` text
DrwEb{R3e3@1lY_b-D_<[-]e5S!}
```

The move sequence, rank conversion, case rule, Backspace handling, and
hash are documented. The accepted competition flag remains unknown. Any
new candidate should come with a clear transformation rule and
independent evidence, or with an exact acceptance response from the
competition judge.
