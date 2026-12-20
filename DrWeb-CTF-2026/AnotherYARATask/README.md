# Another YARA Task

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering / YARA Rule Analysis (analytical) |
| Difficulty | Not Specified |

> **Provenance note.** The source package says this challenge belongs to the Dr.Web CTF 2026 (1405) event. The flag uses the `DrWeb2024{...}` wrapper. This is a reused challenge flag format, and it does not prove the event year. The category and difficulty come from our own analysis, because no official category label was kept. See the [event README](../README.md).

## Challenge Description

The handout is `57o19N_47o54E.7z`, and its password is `drweb`. It contains one text file named `rule`. That file holds an uncompiled YARA rule named `another_yara_task`.

This task is a logic-reconstruction problem. The rule describes a file with string definitions, offset constraints, XOR-modified strings, regular expressions, and match-count conditions. Only one string can satisfy all these constraints. If you reconstruct it, you get the flag. Its announced format is `DrWeb2024{...}`.

The author never compiled the rule (`comment = "new yara rule, this time uncompiled"`). It turns out to be broken in both syntax and meaning. The flag below is reconstructed from what the rule clearly intends. Then the reconstruction is validated against a repaired, executable version of the rule and a concrete 505-byte carrier.

## Technical Background

A YARA rule has three parts: a `meta` section, a `strings` section, and a `condition` section. The condition language can express file-size checks, magic-byte comparisons, file-type predicates, offset relations (`at`, `in`), occurrence counts (`#`), and loops over matched strings.

This rule adds two extra complications:

- **XOR strings.** Several text strings use YARA's `xor` modifier with a key range. The actual bytes in a matching file are the plaintext, XORed with one key from that range.
- **Offset-coupled constraints.** The flag is not written out directly. Its position and contents depend on where `$drweb`, `$date`, `$bracket`, `$mail`, and the short strings `yara`, `rar`, and `ara` match.

The rule also imports the `pe` module, but the `pe.is_pe` branch is a decoy. The real branch explicitly rejects PE, ELF, and Mach-O files and imposes the full set of string constraints.

## Analysis Overview

1. **Extract the rule.** Decrypt `57o19N_47o54E.7z` with the password `drweb` and read the plain-text file `rule`. The extracted rule is saved as [attachments/rule](attachments/rule). It is 4,858 bytes and 211 lines. Its Russian comments are encoded in CP1251, not UTF-8.

2. **Compile the rule.** `yara-python 4.5.4` rejects it. The first error is `rule(115): undefined identifier "hash"`. The rule calls `hash.sha1` without `import "hash"`. After adding that import in memory, the next error is `line 116: syntax error, unexpected ')'` for `@drweb[i)+]`. The transcript is [attachments/validation.log](attachments/validation.log). Closer inspection shows that even with the syntax fixed, several conditions can never be true:
   - `hash.sha1(...) == ""` compares a SHA-1 hex digest with the empty string;
   - `i == 0` is required inside `for any i in (1..#drweb)`, but the loop variable starts at 1;
   - the equation `uint32(@) ^ 0x77186597 == 0x0E7917F6` is required for all six XOR strings. But each string has a different plaintext, so only the `yara` fragment can satisfy it;
   - the per-string counts `# == 3/5/6/6` contradict the global counts `# == 1/7/6`.

3. **Separate the decoy branch from the real condition.** The top-level condition is an `or` of two branches. The first branch checks only `pe.is_pe` and has a misleading comment. The second branch rejects PE, ELF, and Mach-O magic values. Then it checks `uint32(0) == 0x64727765` together with `$hex01 at 4` (`0x62`, the letter `b`). As a little-endian integer, `0x64727765` corresponds to the bytes `65 77 72 64` = `ewrd`. The intended `drwe` prefix would be `0x65777264`. So the rule as written does not literally spell `drweb`. The reconstruction assumes the author wrote the constant in display order and intended a carrier with a `drweb` prefix.

4. **Work out the wrapper layout.** The rule requires `$drweb = "DrWeb"` and `$date = "2024"` to appear together. The regex `$bracket = /\{.{25}\}/` must begin at `@drweb[i] + 9` and must be 27 characters long: `{` + 25 characters + `}`. So the target string has this exact shape:

   ```text
   DrWeb2024{<25 characters>}
   ```

5. **Decode the XOR strings.** The condition relates `uint32(@)` to the constants `0x77186597` and `0x0E7917F6`:

   ```text
   0x77186597 XOR 0x0E7917F6 = 0x79617261
   ```

   `0x79617261` is the ASCII string `yara` read as a big-endian word (`uint32be`). As a little-endian `uint32`, the same bytes are `0x61726179`. Compare `yara` with the rule's first XOR string `"9!2!"` and you get the key `0x40`. The remaining XOR strings decode like this:

   | Rule string | XOR key | Decoded text |
   | --- | ---: | --- |
   | `"9!2!"` | `0x40` | `yara` |
   | `"2!2!"` | `0x40` | `rara` |
   | `"!2!2"` | `0x40` | `arar` |
   | `"!2!4"` | `0x40` | `arat` |
   | `"!72 "` | `0x45` | `drwe` |
   | `"&!m "` | `0x43` | `eb.c` |

6. **Reconstruct the inner 25 characters, part 1.** The rule requires the substring `ara` (`$rara`) to occur exactly six times in the first 15 characters after `{`. If we combine the overlapping fragments `yara`, `rara`, `arar`, and `arat` under that constraint, we get:

   ```text
   yararararararat
   ```

   With those fragments, the six overlapping `ara` occurrences are the only way to get the stated count.

7. **Reconstruct the inner 25 characters, part 2.** The email regex `$mail = /[\w\-\.]{3}@[\w-]{3,14}\.[comruflnet]{2,3}\W/` must match between `@drweb[i] + 21` and `@drweb[i] + 35`. The first three email characters are the trailing `rat` of the 15-character block above. The remaining decoded fragments `drwe` and `eb.c` overlap on `e`, which gives `drweb.c`. The trailing `}` satisfies the `\W` byte after the three-letter top-level domain. The explicit exclusion list rules out `drweb.com`. The only fitting three-letter suffix that starts with `c` and uses allowed letters is `ctf`.

8. **Assemble the flag.** The 15-character first part and the 10-character email make the 25 characters inside the braces:

   ```text
   DrWeb2024{yararararararat@drweb.ctf}
   ```

9. **Validate with an executable repair.** [attachments/validate.py](attachments/validate.py) applies a documented, line-by-line repair list to the original rule. It writes [attachments/rule.repaired](attachments/rule.repaired). The repairs restore the clear intent: remove the impossible `hash.sha1` conditions, correct `$date` to follow `DrWeb`, replace the unreachable `i == 0`, make the bracket loop index real bracket matches, add parentheses to the bitwise comparisons, use `uint32be` for the big-endian constant pair, and drop the contradictory count clauses. The script then builds a 505-byte [carrier](attachments/carrier.bin) around the reconstructed flag. It compiles the repaired rule with `yara-python 4.5.4`. The carrier matches, and the recovered flag is read back from the carrier. Three negative carriers (`drweb.com` instead of `drweb.ctf`, one `ara` fewer, a missing dictionary word) do not match. The full result is in [attachments/validation_repaired.log](attachments/validation_repaired.log).

## Key Findings

- **Flag:** `DrWeb2024{yararararararat@drweb.ctf}`
- **Rule name:** `another_yara_task`
- **Carrier archive:** `57o19N_47o54E.7z` (password `drweb`)
- **Decoded XOR strings:** `yara`, `rara`, `arar`, `arat`, `drwe`, `eb.c`
- **Rule metadata:** includes `autor = "drweb"` and a `writeup` link to `https://drw.sh/hmwuxm`. The rule itself was not published as a compiled indicator.
- **Original rule defects:** missing `import "hash"`, a syntax error on `@drweb[i)+]`, an unreachable `i == 0` loop guard, a SHA-1 digest compared with `""`, a big-endian constant used with `uint32`, unparenthesized bitwise comparisons, and mutually contradictory `#` counts.
- **Validation:** the repaired rule matches the 505-byte carrier under `yara-python 4.5.4`; the three negative carriers are rejected.

## Lessons Learned

- In YARA reverse-engineering puzzles, the `condition` section often carries more information than the `strings` section alone.
- Separate decoy branches, such as a trivial `pe.is_pe` alternative, from the branch with the real constraints before you draw conclusions.
- Short overlapping fragments become unambiguous once you enforce occurrence counts and offset windows.
- Exclusion regexes (`$ex_mail*`) are part of the constraint system. If you ignore them, you can get a plausible but wrong domain such as `drweb.com`.
- A rule that was never compiled can be broken in several independent ways. To finalize a reconstruction, make every repair explicit. Then test a positive carrier and negative variants. Do not trust a text-only reading.
- Endianness matters twice here. `uint32(0)` is little-endian, but the constant pair in the XOR equation was written as a big-endian ASCII word.

## Defensive Insights

- Test detection rules with a YARA engine before deployment. Hand-written rules can contain syntax errors or conditions that can never be true, and a text-only review will not show them.
- Rule authors should avoid huge blocks of irrelevant dictionary strings and dead branches. They hide the intent and make review harder, without adding detection value.
- When you distribute a detection-rule challenge or an indicator, include a matching sample pinned by hash, or a test harness. Then analysts can tell an intended logical solution from a rule that never matches.
- For defenders, YARA's `xor` modifier and offset predicates are useful for hunting lightly obfuscated strings. But combine them with validated file-type and size constraints.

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

The original password-protected archive `57o19N_47o54E.7z` is published under [source/](source/) (password `drweb`). So are the complete extracted package and the unpacked `rule`. The rule text is also included as [attachments/rule](attachments/rule).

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
- **Editorial note:** This is a standardized English rewrite of the source write-up. The source reconstructed the flag by hand, and it also mis-read `uint32(0) == 0x64727765` as `drwe`. This version corrects that reading, documents the rule's compile and logic defects, and adds an executable validation. The original files remain unchanged in the source package and are published under `source/`, including the encrypted handout archive and its unpacked `rule`.
