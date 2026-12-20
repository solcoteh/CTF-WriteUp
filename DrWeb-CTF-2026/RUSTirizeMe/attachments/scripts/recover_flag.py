#!/usr/bin/env python3
"""Recover the RUSTirizeMe flag from the embedded one-character MD5 values."""
from __future__ import annotations

import argparse
import hashlib
import re
from pathlib import Path

# Order observed in the PE disassembly. Each value is an index into the
# original contiguous MD5 list (zero-based).
ORDER = [2, 3, 0, 4, 5, 6, 7, 8, 9, 10, 1, 11, 12, 13]
EXPECTED_HASH_COUNT = 14
HASH_REGION = re.compile(
    rb"APPDATA([0-9a-f]{448})\\Telegram Desktop\\tdata"
)


def recover(sample: Path):
    data = sample.read_bytes()
    match = HASH_REGION.search(data)
    if not match:
        raise ValueError(
            "Could not locate APPDATA + 14 MD5 values + "
            r"\\Telegram Desktop\\tdata"
        )

    blob = match.group(1).decode("ascii")
    hashes = [blob[i:i + 32] for i in range(0, len(blob), 32)]
    if len(hashes) != EXPECTED_HASH_COUNT:
        raise ValueError(f"Expected 14 hashes, found {len(hashes)}")
    if sorted(ORDER) != list(range(EXPECTED_HASH_COUNT)):
        raise ValueError("ORDER is not a permutation of indexes 0..13")

    # The flag alphabet is printable ASCII. Test each one-byte candidate.
    char_for_hash = {}
    for index, digest in enumerate(hashes):
        matches = [
            chr(value)
            for value in range(0x20, 0x7F)
            if hashlib.md5(bytes([value])).hexdigest() == digest
        ]
        if len(matches) != 1:
            raise ValueError(
                f"Hash #{index} had {len(matches)} printable ASCII matches"
            )
        char_for_hash[index] = matches[0]

    stored_order = "".join(char_for_hash[i] for i in range(len(hashes)))
    flag = "".join(char_for_hash[i] for i in ORDER)
    return hashes, char_for_hash, stored_order, flag


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sample", type=Path,
                        help="Path to not_a_stealer.exe")
    args = parser.parse_args()

    hashes, chars, stored_order, flag = recover(args.sample)
    print("Index  MD5                               Character")
    print("-----  --------------------------------  ---------")
    for i, digest in enumerate(hashes):
        shown = repr(chars[i])
        print(f"{i:>5}  {digest}  {shown}")
    print(f"\nCharacters in storage order: {stored_order}")
    print(f"Assembly permutation:        {ORDER}")
    print(f"Recovered flag:              {flag}")


if __name__ == "__main__":
    main()
