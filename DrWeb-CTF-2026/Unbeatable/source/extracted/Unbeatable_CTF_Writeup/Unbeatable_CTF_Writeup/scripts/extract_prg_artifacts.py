#!/usr/bin/env python3
"""Extract embedded source, symbols and binary assets from unbeatable.prg."""
from __future__ import annotations
import argparse
import zlib
from pathlib import Path

LOAD_ADDRESS = 0x0801


def file_offset(address: int) -> int:
    # A PRG starts with a two-byte little-endian load address.
    return address - LOAD_ADDRESS + 2


def memory_slice(prg: bytes, start: int, end_exclusive: int) -> bytes:
    return prg[file_offset(start) : file_offset(end_exclusive)]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prg", type=Path, help="Extracted C64 PRG file")
    parser.add_argument("--out", type=Path, default=Path("extracted"), help="Output directory")
    args = parser.parse_args()

    prg = args.prg.read_bytes()
    load = int.from_bytes(prg[:2], "little")
    if load != LOAD_ADDRESS:
        raise SystemExit(f"Unexpected PRG load address: ${load:04X}")
    args.out.mkdir(parents=True, exist_ok=True)

    # Binary assets and memory segments described by the embedded source.
    assets = {
        "ode_to_64.bin": (0x1000, 0x2291),
        "resources.bin": (0x2291, 0x3000),
        "lowercase_charset.64c": (0x3000, 0x4000),
        "main_program.bin": (0x4000, 0x5000),
    }
    for name, (start, end) in assets.items():
        data = memory_slice(prg, start, end)
        (args.out / name).write_bytes(data)
        print(f"[+] {name}: ${start:04X}-${end - 1:04X}, {len(data)} bytes")

    gzip_offset = file_offset(0x5000)
    decompressor = zlib.decompressobj(31)
    source_text = decompressor.decompress(prg[gzip_offset:])
    if not decompressor.eof:
        raise SystemExit("Embedded sources.txt.gz stream did not reach EOF")
    gzip_member = prg[gzip_offset : gzip_offset + (len(prg[gzip_offset:]) - len(decompressor.unused_data))]
    symbol_table = decompressor.unused_data

    (args.out / "sources.txt.gz").write_bytes(gzip_member)
    (args.out / "sources.txt").write_bytes(source_text)
    (args.out / "crackme.sym").write_bytes(symbol_table)
    print(f"[+] sources.txt.gz: {len(gzip_member)} bytes")
    print(f"[+] sources.txt: {len(source_text)} bytes")
    print(f"[+] crackme.sym: {len(symbol_table)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
