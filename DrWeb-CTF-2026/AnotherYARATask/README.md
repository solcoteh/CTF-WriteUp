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

The source report notes that the rule is uncompiled and that no YARA engine or matching carrier file was used to validate it. The solution below is therefore a reconstruction of the rule's intended logic.

## Technical Background

YARA rules consist of a `meta` section, a `strings` section, and a `condition` section. The condition language can express file-size checks, magic-byte comparisons, file-type predicates, offset relations (`at`, `in`), occurrence counts (`#`), and loops over matched strings.

This rule adds two complications:

- **XOR strings.** Several text strings use YARA's `xor` modifier with a key range. The actual bytes in a matching file are the plaintext XORed with one key from that range.
- **Offset-coupled constraints.** The flag is not written out directly. Its placement and contents are constrained relative to matches of `$drweb`, `$date`, `$bracket`, `$mail`, and the short strings `yara`, `rar`, and `ara`.

The rule also imports the `pe` module, but the `pe.is_pe` branch is a decoy: the real branch explicitly rejects PE, ELF, and Mach-O files and imposes the full set of string constraints.

## Analysis Overview

1. **Extract the rule.** Decrypt `57o19N_47o54E.7z` with the password `drweb` and read the plain-text file `rule`. The extracted rule is preserved as [attachments/rule](attachments/rule).

2. **Separate the decoy branch from the real condition.** The top-level condition is an `or` of two branches. The first branch checks only `pe.is_pe` and carries a misleading comment. The second branch rejects PE, ELF, and Mach-O magic values and then checks `uint32(0) == 0x64727765` together with `$hex01 at 4` (`0x62`, the letter `b`). Read as a little-endian integer, `0x64727765` corresponds to the bytes `65 77 72 64` = `ewrd`; the intended `drwe` prefix would be `0x65777264`. The rule as written therefore does not literally spell `drweb`; the reconstruction below assumes the author wrote the constant in display order and intended a `drweb`-prefixed carrier.

3. **Fix the wrapper layout.** The rule requires `$drweb = "DrWeb"` and `$date = "2024"` to appear together. The regex `$bracket = /\{.{25}\}/` must begin at `@drweb[i] + 9` and must have length 27, namely `{` + 25 characters + `}`. The target string therefore has the exact shape:

   ```text
   DrWeb2024{<25 characters>}
   ```

4. **Decode the XOR strings.** The condition relates `uint32(@)` to the constants `0x77186597` and `0x0E7917F6`:

   ```text
   0x77186597 XOR 0x0E7917F6 = 0x79617261
   ```

   The original analysis maps this value to the string `yara`. Comparing the plaintext `yara` with the rule's first XOR string `"9!2!"` gives the key `0x40`. The remaining XOR strings decode as follows:

   | Rule string | XOR key | Decoded text |
   | --- | ---: | --- |
   | `"9!2!"` | `0x40` | `yara` |
   | `"2!2!"` | `0x40` | `rara` |
   | `"!2!2"` | `0x40` | `arar` |
   | `"!2!4"` | `0x40` | `arat` |
   | `"!72 "` | `0x45` | `drwe` |
   | `"&!m "` | `0x43` | `eb.c` |

5. **Reconstruct the inner 25 characters, part 1.** The rule requires the substring `ara` (`$rara`) to occur exactly six times inside the first 15 characters after `{`. Combining the overlapping fragments `yara`, `rara`, `arar`, and `arat` under that constraint gives:

   ```text
   yararararararat
   ```

   The six overlapping `ara` occurrences are the only way to satisfy the stated count with those fragments.

6. **Reconstruct the inner 25 characters, part 2.** The email regex `$mail = /[\w\-\.]{3}@[\w-]{3,14}\.[comruflnet]{2,3}\W/` must match between `@drweb[i] + 21` and `@drweb[i] + 35`. The first three email characters are the trailing `rat` of the 15-character block above. The remaining decoded fragments `drwe` and `eb.c` overlap on `e` to produce `drweb.c`, and the trailing `}` satisfies the `\W` byte after the three-letter top-level domain. The explicit exclusion list rules out `drweb.com`; the only three-letter suffix beginning with `c` and composed of allowed letters that fits is `ctf`.

7. **Assemble the flag.** The 15-character first part and the 10-character email form the 25 characters inside the braces:

   ```text
   DrWeb2024{yararararararat@drweb.ctf}
   ```

## Key Findings

- **Flag:** `DrWeb2024{yararararararat@drweb.ctf}`
- **Rule name:** `another_yara_task`
- **Carrier archive:** `57o19N_47o54E.7z` (password `drweb`)
- **Decoded XOR strings:** `yara`, `rara`, `arar`, `arat`, `drwe`, `eb.c`
- **Rule metadata:** includes `autor = "drweb"` and a `writeup` link to `https://drw.sh/hmwuxm`; the rule itself was not published as a compiled indicator.
- **Validation caveat:** the rule is uncompiled and no 505-byte carrier file is preserved in the package. The rule also contains a `filesize == 505` requirement, so a complete matching object would need enough dictionary/decoy content to reach that size. The flag above is the reconstructed 34-byte string dictated by the string, offset, count, and regex constraints; full YARA runtime matching was not reproduced.
- **Engine check:** `yara-python 4.5.4` rejects the published rule. It reports `rule(115): undefined identifier "hash"` (the rule uses `hash.sha1` without `import "hash"`); after adding that import in memory it reports `line 116: syntax error, unexpected ')'` for `@drweb[i)+]`. The file is 4,858 bytes, 211 lines, with CP1251-encoded Russian comments (not UTF-8). The transcript is [attachments/validation.log](attachments/validation.log); the rule itself is preserved unchanged.

## Lessons Learned

- In YARA-reverse-engineering puzzles, the `condition` section often carries more information than the `strings` section alone.
- Decoy branches such as a trivial `pe.is_pe` alternative should be separated from the branch that contains the real constraints before drawing conclusions.
- Short overlapping fragments become unambiguous once occurrence counts and offset windows are enforced.
- Exclusion regexes (`$ex_mail*`) are part of the constraint system; ignoring them can lead to plausible but wrong domains such as `drweb.com`.
- An uncompiled rule should be parsed as a specification, not assumed to run. Syntax irregularities and missing imports are material limitations to record, and a YARA engine should be run before any claim of a matching carrier.

## Defensive Insights

- Detection rules should be tested with a YARA engine before deployment; hand-written rules can contain syntax errors or unsatisfiable constraints that are invisible during a text-only review.
- Rule authors should avoid huge blocks of irrelevant dictionary strings and dead branches, because they obscure intent and make review harder without adding detection value.
- When distributing a detection-rule challenge or indicator, include a hash-pinned matching sample or a test harness so that analysts can distinguish an intended logical solution from a rule that never matches.
- For defenders, YARA's `xor` modifier and offset predicates are useful for hunting lightly obfuscated strings, but they should be combined with validated file-type and size constraints.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [attachments/rule](attachments/rule) | Uncompiled YARA rule extracted from `57o19N_47o54E.7z` |
| [attachments/validation.log](attachments/validation.log) | `yara-python 4.5.4` compile errors and file-encoding notes |
| [source/](source/) | Original package, full extracted source tree, and recursively unpacked nested archives; file inventory in [source-manifest.tsv](../source-manifest.tsv) |
| [assets/.gitkeep](assets/.gitkeep) | Placeholder; the challenge supplied no image assets |

The original password-protected archive `57o19N_47o54E.7z`, the complete extracted package, and the unpacked `rule` (password `drweb`) are published under [source/](source/). The rule text is also included as [attachments/rule](attachments/rule).

## References

- [YARA documentation — Writing YARA rules](https://yara.readthedocs.io/en/stable/writingrules.html)
- [YARA documentation — String modifiers (`xor`, `fullword`, `nocase`)](https://yara.readthedocs.io/en/stable/writingrules.html#string-modifiers)
- [YARA documentation — `pe` module](https://yara.readthedocs.io/en/stable/modules/pe.html)

## Original Source

- **Original package:** `Writeup_57o19N_47o54E/` (archive `Writeup_57o19N_47o54E.zip`).
- **Original language:** Persian.
- **Materials used:** `Writeup_57o19N_47o54E_another_yara_task.md` and the extracted `rule` from `57o19N_47o54E.7z`.
- **Editorial note:** This is a standardized English rewrite of the source write-up. The original files remain unchanged in the source package and are published under `source/`, including the encrypted handout archive and its unpacked `rule`.
