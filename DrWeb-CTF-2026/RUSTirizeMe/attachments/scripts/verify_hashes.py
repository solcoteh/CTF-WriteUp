#!/usr/bin/env python3
"""Independent consistency check for the recovered flag and embedded MD5s."""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path

from recover_flag import ORDER, recover

EXPECTED_FLAG = "DrWeb{T1nyFl6}"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sample", type=Path,
                        help="Path to not_a_stealer.exe")
    args = parser.parse_args()

    hashes, chars, stored_order, flag = recover(args.sample)

    assert len(hashes) == 14
    assert len(ORDER) == 14
    assert flag == EXPECTED_FLAG, (flag, EXPECTED_FLAG)

    for index, digest in enumerate(hashes):
        actual = hashlib.md5(chars[index].encode("ascii")).hexdigest()
        assert actual == digest, f"MD5 mismatch at index {index}"

    print("[+] All 14 one-character MD5 values validate.")
    print(f"[+] Stored-order text: {stored_order}")
    print(f"[+] Reordered flag:    {flag}")
    print("[+] Flag verification: PASS")


if __name__ == "__main__":
    main()
