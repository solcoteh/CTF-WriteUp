#!/usr/bin/env python3
"""Static XOR decoder for the Pytuition CTF challenge."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

PART1 = "BtQcd4642}j5R3Y0c1Y"
PART2 = "36k5Yv_1n6hYb5l2PS{"
XOR_KEY = 0x06

EXPECTED_FLAG = "DrWeb2024{l3T5_6e7_50m3_pY7h0n_d3j4VU}"


def decode(part1: str = PART1, part2: str = PART2, key: int = XOR_KEY) -> str:
    """Join the two ciphertext fragments and decode each character with XOR."""
    encrypted = part1 + part2
    return "".join(chr(ord(char) ^ key) for char in encrypted)


def verify_binary(path: Path, expected_constant: str, label: str) -> None:
    """Check that the expected ASCII constant occurs in a binary file."""
    try:
        data = path.read_bytes()
    except OSError as exc:
        raise SystemExit(f"[-] Cannot read {path}: {exc}") from exc

    if expected_constant.encode("ascii") not in data:
        raise SystemExit(
            f"[-] Expected {label} constant was not found in {path}. "
            "The binary may be packed differently or the extracted file may be wrong."
        )
    print(f"[+] {label} constant found in: {path}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Decode the two XOR-obfuscated Pytuition CTF strings."
    )
    parser.add_argument(
        "--verify",
        nargs=2,
        metavar=("PART1_BIN", "PART2_BIN"),
        help="also verify each encoded constant occurs in its corresponding binary",
    )
    args = parser.parse_args()

    if args.verify:
        verify_binary(Path(args.verify[0]), PART1, "Part 1")
        verify_binary(Path(args.verify[1]), PART2, "Part 2")

    flag = decode()
    print("[+] Decoded flag:")
    print(flag)

    if flag != EXPECTED_FLAG:
        print("[-] Internal consistency check failed.", file=sys.stderr)
        return 1

    print("[+] Length:", len(flag))
    print("[+] XOR key: 0x%02X" % XOR_KEY)
    print("[+] Internal consistency check: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
