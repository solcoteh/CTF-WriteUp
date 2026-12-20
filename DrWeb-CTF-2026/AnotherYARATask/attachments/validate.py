#!/usr/bin/env python3
"""Validate the AnotherYARATask reconstruction against an executable rule.

The published ``rule`` cannot be executed:
  * it does not compile (``hash.sha1`` without ``import "hash"``, then a
    syntax error on ``@drweb[i)+]``);
  * even after fixing the syntax it contains impossible conjuncts
    (``hash.sha1(...) == ""``, ``i == 0`` inside ``for any i in (1..#drweb)``,
    ``uint32(@) ^ ... == ...`` required for six different XOR strings).

This script applies a documented, line-by-line set of repairs that restore the
evident intent, compiles the result with yara-python, and validates it against
a generated 505-byte carrier built around the reconstructed flag.  Negative
carriers (wrong TLD, one ``ara`` less, a missing dictionary word) must not
match.

Requires yara-python (tested with 4.5.4).

Usage:
    python validate.py [--write]
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
RULE = HERE / "rule"
REPAIRED_RULE = HERE / "rule.repaired"
CARRIER = HERE / "carrier.bin"
LOG = HERE / "validation_repaired.log"

RULE_SHA256 = "e16fbc3cec68e7ea5d7ed93562b99a82c6bc1a01eae8f45b603ee0f991a1b3f8"
FLAG = "DrWeb2024{yararararararat@drweb.ctf}"
CARRIER_BYTES = 505

DICT_WORDS = [
    "guerrilla", "incongruous", "distance", "representative", "payable",
    "section", "excavation", "vacuum", "backyard", "cooperation",
    "ratification", "courtyard", "winrar", "crowd", "sport", "conviction",
    "pottery", "flesh", "barrier", "filter", "donor", "horizon", "budget",
    "rarity", "mature", "patient", "payment", "suspect", "thaw", "routine",
    "bulletin", "brother", "virgin", "network", "wilderness", "payer",
    "suspectable", "to",
]

# 1-based line number, expected content after strip(), replacement lines
# (None deletes the line).  Applied from the bottom up.
LINE_EDITS = [
    (115, 'hash.sha1(@drweb[i], @drweb[i)+] == ""', None),
    (116, "and", None),
    (117, 'hash.sha1(@drweb[i], @drweb[i)+] == ""', None),
    (118, "and", None),
    (123, "$date at (i+4)", "\t\t\t\t$date at (@drweb[i]+5)"),
    (129, "for all k in (#bracket..!bracket-15) : (", "\t\t\t\tfor all k in (1..#bracket) : ("),
    (130, "uint32(@bracket[k]) & 0x60606060 == uint32(0x60606060)",
          "\t\t\t\t\t(uint32(@bracket[k]+1) & 0x60606060) == 0x60606060"),
    (134, "and", None),
    (135, "uint32(@) ^ 0x77186597 == 0x0E7917F6", None),
    (136, ")", "\t\t\t\t\t)\n"
               "\t\t\t\t\tand\n"
               "\t\t\t\t\t(uint32be(@xor_string1) ^ 0x77186597) == 0x0E7917F6"),
    (141, "and", None), (142, "# == 3", None),
    (147, "and", None), (148, "# == 5", None),
    (153, "and", None), (154, "# == 6", None),
    (159, "and", None), (160, "# == 6", None),
    (165, "and", None), (166, "# < 15", None),
    (181, "i == 0", "\t\t\t\ti == 1"),
    (185, "and", None),
    (186, "for any of ($rat*) : (", None),
    (187, "# == 1", None),
    (188, ")", None),
]

REPAIR_NOTES = [
    "removed the two malformed hash.sha1(...) == \"\" conjuncts (syntax error; a SHA-1 digest is never empty)",
    "$date at (i+4) -> $date at (@drweb[i]+5): i is an occurrence index, not an offset, and '2024' follows 'DrWeb'",
    "i == 0 -> i == 1: the loop enumerates 1..#drweb",
    "bracket loop range (#bracket..!bracket-15) -> (1..#bracket), uint32(@bracket[k]) -> uint32(@bracket[k]+1) and the mask comparison parenthesized (YARA gives == higher precedence than &)",
    "uint32(@) equation moved from every XOR string to $xor_string1; uint32 -> uint32be because the author's constant pair encodes 'yara' as a big-endian word, and the XOR comparison parenthesized",
    "removed the # == N clauses inside for-all blocks; in YARA # is the global count and they contradict the global block",
    "removed the global $rat count == 1; it is impossible because $dict11 'ratification' contains 'rat'",
]


def build_repaired_rule() -> str:
    raw = RULE.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == RULE_SHA256
    lines = raw.decode("latin-1").replace("\r\n", "\n").split("\n")
    for number, expected, replacement in sorted(LINE_EDITS, reverse=True):
        line = lines[number - 1]
        assert line.strip() == expected, (number, line.strip(), expected)
        if replacement is None:
            del lines[number - 1]
        else:
            lines[number - 1] = replacement
    return "\n".join(lines)


def build_carrier() -> bytes:
    data = bytearray(b"ewrdb" + FLAG.encode("ascii") + b" ")
    data += b" ".join(word.encode("ascii") for word in DICT_WORDS)
    data += b" able mention "
    if len(data) > CARRIER_BYTES:
        raise ValueError(f"carrier content already {len(data)} bytes")
    data += b"x" * (CARRIER_BYTES - len(data))
    assert len(data) == CARRIER_BYTES
    return bytes(data)


def substring_count(haystack: bytes, needle: bytes) -> int:
    count = 0
    start = 0
    while True:
        index = haystack.find(needle, start)
        if index == -1:
            return count
        count += 1
        start = index + 1  # overlapping occurrences, like YARA


def check_carrier(carrier: bytes) -> dict[str, object]:
    text = carrier.lower()
    assert carrier[:4] == b"ewrd" and carrier[4:5] == b"b"
    assert FLAG.encode() in carrier
    assert carrier.index(b"DrWeb") == 5
    counts = {
        "rat": substring_count(text, b"rat"),
        "rar": substring_count(text, b"rar"),
        "rara": substring_count(text, b"ara"),
        "pay": substring_count(text, b"pay"),
        "tion": substring_count(text, b"tion"),
        "able": substring_count(text, b"able"),
    }
    expected = {"rat": 3, "rar": 7, "rara": 6, "pay": 3, "tion": 6, "able": 3}
    assert counts == expected, (counts, expected)
    for word in DICT_WORDS:
        assert word.encode() in carrier, word
    return {"counts": counts, "drweb_offset": carrier.index(b"DrWeb"), "mail_offset": carrier.index(b"rat@drweb")}


def flag_from_carrier(carrier: bytes) -> str:
    start = carrier.index(b"DrWeb")
    open_brace = carrier.index(b"{", start)
    close_brace = carrier.index(b"}", open_brace)
    return carrier[start:close_brace + 1].decode("ascii")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--write", action="store_true", help="write rule.repaired and carrier.bin")
    args = parser.parse_args()

    import yara

    repaired = build_repaired_rule()
    carrier = build_carrier()
    facts = check_carrier(carrier)
    assert flag_from_carrier(carrier) == FLAG

    if args.write:
        REPAIRED_RULE.write_text(repaired, encoding="latin-1", newline="\n")
        CARRIER.write_bytes(carrier)

    try:
        rules = yara.compile(source=repaired)
    except yara.SyntaxError as exc:
        print(f"[-] repaired rule still does not compile: {exc}")
        return 1

    matches = rules.match(data=carrier)
    assert matches, "carrier did not match the repaired rule"
    match = matches[0]
    offsets = {}
    for string_match in match.strings:
        instance = string_match.instances[0]
        offsets[string_match.identifier] = instance.offset
    assert offsets["$drweb"] == 5
    assert offsets["$bracket"] == 14
    assert offsets["$xor_string1"] == 15

    negatives = {
        "tld-drweb.com": carrier.replace(b"drweb.ctf", b"drweb.com"),
        "five-ara": carrier.replace(b"yararararararat", b"yararararararax"),
        "missing-dict-word": carrier.replace(b"incongruous", b"incongruouz"),
    }
    results = {}
    for name, variant in negatives.items():
        assert len(variant) == CARRIER_BYTES
        results[name] = not rules.match(data=variant)
    assert all(results.values()), results

    summary = {
        "rule_sha256": RULE_SHA256,
        "repaired_rule_sha256": hashlib.sha256(repaired.encode("latin-1")).hexdigest(),
        "carrier_sha256": hashlib.sha256(carrier).hexdigest(),
        "carrier_bytes": len(carrier),
        "yara_version": yara.__version__,
        "flag": FLAG,
        "match": True,
        "match_offsets": offsets,
        "negative_carriers": results,
        "repairs": REPAIR_NOTES,
        **facts,
    }
    print(json.dumps(summary, indent=2))
    if args.write:
        LOG.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")
        print(f"[+] wrote {REPAIRED_RULE.name}, {CARRIER.name}, {LOG.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
