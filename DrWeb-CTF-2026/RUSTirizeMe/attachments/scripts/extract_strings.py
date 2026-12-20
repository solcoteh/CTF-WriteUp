#!/usr/bin/env python3
"""Extract printable ASCII and UTF-16LE strings with file offsets."""
from __future__ import annotations

import argparse
import re
from pathlib import Path


def extract_ascii(data: bytes, minimum: int = 4):
    pattern = rb"[\x20-\x7e]{" + str(minimum).encode() + rb",}"
    for match in re.finditer(pattern, data):
        yield match.start(), match.group().decode("ascii", "replace")


def extract_utf16le(data: bytes, minimum: int = 3):
    pattern = rb"(?:[\x20-\x7e]\x00){" + str(minimum).encode() + rb",}"
    for match in re.finditer(pattern, data):
        raw = match.group()
        yield match.start(), raw.decode("utf-16le", "replace")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sample", type=Path, help="Path to the sample")
    parser.add_argument("--out", type=Path, default=Path("evidence"),
                        help="Output directory (default: evidence)")
    parser.add_argument("--minimum", type=int, default=4,
                        help="Minimum ASCII run length (default: 4)")
    args = parser.parse_args()

    data = args.sample.read_bytes()
    args.out.mkdir(parents=True, exist_ok=True)

    ascii_path = args.out / "strings_ascii.txt"
    with ascii_path.open("w", encoding="utf-8") as f:
        for offset, value in extract_ascii(data, args.minimum):
            f.write(f"{offset:08x}  {value}\n")

    utf16_path = args.out / "strings_utf16le.txt"
    with utf16_path.open("w", encoding="utf-8") as f:
        for offset, value in extract_utf16le(data, max(3, args.minimum - 1)):
            f.write(f"{offset:08x}  {value}\n")

    print(f"Wrote: {ascii_path}")
    print(f"Wrote: {utf16_path}")


if __name__ == "__main__":
    main()
