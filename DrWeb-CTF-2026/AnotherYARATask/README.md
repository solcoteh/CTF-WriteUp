# Another YARA Task

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering / YARA Rule Analysis (analytical) |
| Difficulty | Not Specified |

> **Provenance note.** The source package dates the challenge to the Dr.Web CTF 2026 (1405) event window. The flag uses the `DrWeb2024{...}` wrapper, which is a reused challenge flag format and not evidence of the event year. Category and difficulty are analytical because no official category label was preserved. See the [event README](../README.md).

## Challenge Description

The handout is `57o19N_47o54E.7z`, protected with the password `drweb`. It contains a single text file named `rule`, holding an uncompiled YARA rule named `another_yara_task`.

The task is a logic-reconstruction problem: the rule describes a file through string definitions, offset constraints, XOR-modified strings, regular expressions, and match-count conditions. Reconstructing the only string that can satisfy those constraints yields the flag, whose announced format is `DrWeb2024{...}`.

The rule was never compiled by its author (`comment = "new yara rule, this time uncompiled"`), and it turns out to be both syntactically and semantically broken. The flag below is reconstructed from the rule's evident intent, and the reconstruction is then validated against an executable repair of the rule and a concrete 505-byte carrier.

## Technical Background

YARA rules consist of a `meta` section, a `strings` section, and a `condition` section. The condition language can express file-size checks, magic-byte comparisons, file-type predicates, offset relations (`at`, `in`), occurrence counts (`#`), and loops over matched strings.

This rule adds two complications:

- **XOR strings.** Several text strings use YARA's `xor` modifier with a key range. The actual bytes in a matching file are the plaintext XORed with one key from that range.
- **Offset-coupled constraints.** The flag is not written out directly. Its placement and contents are constrained relative to matches of `$drweb`, `$date`, `$bracket`, `$mail`, and the short strings `yara`, `rar`, and `ara`.

The rule also imports the `pe` module, but the `pe.is_pe` branch is a decoy: the real branch explicitly rejects PE, ELF, and Mach-O files and imposes the full set of string constraints.

## Analysis Overview

1. **Extract the rule.** Decrypt `57o19N_47o54E.7z` with the password `drweb` and read the plain-text file `rule`. The extracted rule is preserved as [attachments/rule](attachments/rule). It is 4,858 bytes and 211 lines, with Russian comments encoded in CP1251 rather than UTF-8.

2. **Compile the rule.** `yara-python 4.5.4` rejects it. The first error is `rule(115): undefined identifier "hash"`, because the rule calls `hash.sha1` without `import "hash"`; after adding that import in memory, the next error is `line 116: syntax error, unexpected ')'` for `@drweb[i)+]`. The transcript is [attachments/validation.log](attachments/validation.log). Further inspection shows that even with the syntax fixed, several conjuncts can never hold:
   - `hash.sha1(...) == ""` compares a SHA-1 hex digest with the empty string;
   - `i == 0` is required inside `for any i in (1..#drweb)`, whose loop variable starts at 1;
   - the equation `uint32(@) ^ 0x77186597 == 0x0E7917F6` is required for all six XOR strings, but each string has different plaintext, so only the `yara` fragment can satisfy it;
   - the per-string counts `# == 3/5/6/6` contradict the global counts `# == 1/7/6`.

3. **Separate the decoy branch from the real condition.** The top-level condition is an `or` of two branches. The first branch checks only `pe.is_pe` and carries a misleading comment. The second branch rejects PE, ELF, and Mach-O magic values and then checks `uint32(0) == 0x64727765` together with `$hex01 at 4` (`0x62`, the letter `b`). Read as a little-endian integer, `0x64727765` corresponds to the bytes `65 77 72 64` = `ewrd`; the intended `drwe` prefix would be `0x65777264`. The rule as written therefore does not literally spell `drweb`; the reconstruction assumes the author wrote the constant in display order and intended a `drweb`-prefixed carrier.

4. **Fix the wrapper layout.** The rule requires `$drweb = "DrWeb"` and `$date = "2024"` to appear together. The regex `$bracket = /\{.{25}\}/` must begin at `@drweb[i] + 9` and must have length 27, namely `{` + 25 characters + `}`. The target string therefore has the exact shape:

   ```text
   DrWeb2024{<25 characters>}
   ```

5. **Decode the XOR strings.** The condition relates `uint32(@)` to the constants `0x77186597` and `0x0E7917F6`:

   ```text
   0x77186597 XOR 0x0E7917F6 = 0x79617261
   ```

   `0x79617261` is the ASCII string `yara` read as a big-endian word (`uint32be`); as a little-endian `uint32` the same bytes are `0x61726179`. Comparing `yara` with the rule's first XOR string `"9!2!"` gives the key `0x40`. The remaining XOR strings decode as follows:

   | Rule string | XOR key | Decoded text |
   | --- | ---: | --- |
   | `"9!2!"` | `0x40` | `yara` |
   | `"2!2!"` | `0x40` | `rara` |
   | `"!2!2"` | `0x40` | `arar` |
   | `"!2!4"` | `0x40` | `arat` |
   | `"!72 "` | `0x45` | `drwe` |
   | `"&!m "` | `0x43` | `eb.c` |

6. **Reconstruct the inner 25 characters, part 1.** The rule requires the substring `ara` (`$rara`) to occur exactly six times inside the first 15 characters after `{`. Combining the overlapping fragments `yara`, `rara`, `arar`, and `arat` under that constraint gives:

   ```text
   yararararararat
   ```

   The six overlapping `ara` occurrences are the only way to satisfy the stated count with those fragments.

7. **Reconstruct the inner 25 characters, part 2.** The email regex `$mail = /[\w\-\.]{3}@[\w-]{3,14}\.[comruflnet]{2,3}\W/` must match between `@drweb[i] + 21` and `@drweb[i] + 35`. The first three email characters are the trailing `rat` of the 15-character block above. The remaining decoded fragments `drwe` and `eb.c` overlap on `e` to produce `drweb.c`, and the trailing `}` satisfies the `\W` byte after the three-letter top-level domain. The explicit exclusion list rules out `drweb.com`; the only three-letter suffix beginning with `c` and composed of allowed letters that fits is `ctf`.

8. **Assemble the flag.** The 15-character first part and the 10-character email form the 25 characters inside the braces:

   ```text
   DrWeb2024{yararararararat@drweb.ctf}
   ```

9. **Validate with an executable repair.** [attachments/validate.py](attachments/validate.py) applies a documented, line-by-line repair list to the original rule and writes [attachments/rule.repaired](attachments/rule.repaired). The repairs restore the evident intent: remove the impossible `hash.sha1` conjuncts, correct `$date` to follow `DrWeb`, replace the unreachable `i == 0`, make the bracket loop index real bracket matches, parenthesize the bitwise comparisons, use `uint32be` for the big-endian constant pair, and drop the contradictory count clauses. The script then builds a 505-byte [carrier](attachments/carrier.bin) around the reconstructed flag and compiles the repaired rule with `yara-python 4.5.4`. The carrier matches, the recovered flag is read back from the carrier, and three negative carriers (`drweb.com` instead of `drweb.ctf`, one `ara` fewer, a missing dictionary word) do not match. The full result is in [attachments/validation_repaired.log](attachments/validation_repaired.log).

## Key Findings

- **Flag:** `DrWeb2024{yararararararat@drweb.ctf}`
- **Rule name:** `another_yara_task`
- **Carrier archive:** `57o19N_47o54E.7z` (password `drweb`)
- **Decoded XOR strings:** `yara`, `rara`, `arar`, `arat`, `drwe`, `eb.c`
- **Rule metadata:** includes `autor = "drweb"` and a `writeup` link to `https://drw.sh/hmwuxm`; the rule itself was not published as a compiled indicator.
- **Original rule defects:** missing `import "hash"`, a syntax error on `@drweb[i)+]`, an unreachable `i == 0` loop guard, a SHA-1 digest compared with `""`, a big-endian constant used with `uint32`, unparenthesized bitwise comparisons, and mutually contradictory `#` counts.
- **Validation:** the repaired rule matches the 505-byte carrier under `yara-python 4.5.4`; the three negative carriers are rejected.

## Lessons Learned

- In YARA-reverse-engineering puzzles, the `condition` section often carries more information than the `strings` section alone.
- Decoy branches such as a trivial `pe.is_pe` alternative should be separated from the branch that contains the real constraints before drawing conclusions.
- Short overlapping fragments become unambiguous once occurrence counts and offset windows are enforced.
- Exclusion regexes (`$ex_mail*`) are part of the constraint system; ignoring them can lead to plausible but wrong domains such as `drweb.com`.
- A rule that was never compiled can be broken in several independent ways. Finalizing a reconstruction means making every repair explicit, then testing both a positive carrier and negative variants, rather than trusting a text-only reading.
- Endianness matters twice here: `uint32(0)` is little-endian, while the constant pair in the XOR equation was written as a big-endian ASCII word.

## Defensive Insights

- Detection rules should be tested with a YARA engine before deployment; hand-written rules can contain syntax errors or unsatisfiable constraints that are invisible during a text-only review.
- Rule authors should avoid huge blocks of irrelevant dictionary strings and dead branches, because they obscure intent and make review harder without adding detection value.
- When distributing a detection-rule challenge or indicator, include a hash-pinned matching sample or a test harness so that analysts can distinguish an intended logical solution from a rule that never matches.
- For defenders, YARA's `xor` modifier and offset predicates are useful for hunting lightly obfuscated strings, but they should be combined with validated file-type and size constraints.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [attachments/rule](attachments/rule) | Original uncompiled YARA rule extracted from `57o19N_47o54E.7z` (preserved unchanged) |
| [attachments/rule.repaired](attachments/rule.repaired) | Executable repair of the rule, generated by `validate.py` |
| [attachments/carrier.bin](attachments/carrier.bin) | 505-byte carrier matching the repaired rule |
| [attachments/validate.py](attachments/validate.py) | Applies the documented repairs, builds the carrier, and runs positive/negative YARA checks |
| [attachments/validation.log](attachments/validation.log) | `yara-python 4.5.4` compile errors for the original rule and file-encoding notes |
| [attachments/validation_repaired.log](attachments/validation_repaired.log) | Match offsets, counts, repairs, and negative-carrier results for the repaired rule |
| [source/](source/) | Original package, full extracted source tree, and recursively unpacked nested archives; file inventory in [source-manifest.tsv](../source-manifest.tsv) |
| [assets/.gitkeep](assets/.gitkeep) | Placeholder; the challenge supplied no image assets |

The original password-protected archive `57o19N_47o54E.7z`, the complete extracted package, and the unpacked `rule` (password `drweb`) are published under [source/](source/). The rule text is also included as [attachments/rule](attachments/rule).

## References

- [YARA documentation — Writing YARA rules](https://yara.readthedocs.io/en/stable/writingrules.html)
- [YARA documentation — String modifiers (`xor`, `fullword`, `nocase`)](https://yara.readthedocs.io/en/stable/writingrules.html#string-modifiers)
- [YARA documentation — Operator precedence](https://yara.readthedocs.io/en/stable/writingrules.html#operators)
- [YARA documentation — `pe` module](https://yara.readthedocs.io/en/stable/modules/pe.html)
- [YARA documentation — `hash` module](https://yara.readthedocs.io/en/stable/modules/hash.html)

## Original Source

- **Original package:** `Writeup_57o19N_47o54E/` (archive `Writeup_57o19N_47o54E.zip`).
- **Original language:** Persian.
- **Materials used:** `Writeup_57o19N_47o54E_another_yara_task.md` and the extracted `rule` from `57o19N_47o54E.7z`.
- **Editorial note:** This is a standardized English rewrite of the source write-up, which reconstructed the flag by hand and also mis-read `uint32(0) == 0x64727765` as `drwe`. This version corrects that reading, documents the rule's compile and logic defects, and adds an executable validation. The original files remain unchanged in the source package and are published under `source/`, including the encrypted handout archive and its unpacked `rule`.
