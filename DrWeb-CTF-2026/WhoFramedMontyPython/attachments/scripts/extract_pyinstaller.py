#!/usr/bin/env python3
"""Extract the CArchive entries from a PyInstaller one-file ELF."""
from __future__ import annotations
import argparse
import struct
import zlib
from pathlib import Path

COOKIE = b"MEI\x0c\x0b\x0a\x0b\x0e"
COOKIE_SIZE = 88


def extract(executable: Path, output_dir: Path) -> list[dict]:
    data = executable.read_bytes()
    cookie_pos = data.rfind(COOKIE)
    if cookie_pos < 0:
        raise ValueError("PyInstaller CArchive cookie not found")
    pkg_length, toc_offset, toc_length, pyvers = struct.unpack_from(">IIII", data, cookie_pos + 8)
    pylib = data[cookie_pos + 24:cookie_pos + COOKIE_SIZE].split(b"\0", 1)[0].decode("ascii", "replace")
    archive_start = cookie_pos + COOKIE_SIZE - pkg_length
    toc_start = archive_start + toc_offset
    toc = data[toc_start:toc_start + toc_length]
    if len(toc) != toc_length:
        raise ValueError("Truncated PyInstaller TOC")

    output_dir.mkdir(parents=True, exist_ok=True)
    entries = []
    pos = 0
    while pos < len(toc):
        entry_size = struct.unpack_from(">I", toc, pos)[0]
        if entry_size < 18 or pos + entry_size > len(toc):
            raise ValueError(f"Invalid TOC entry at {pos}")
        offset, compressed_size, uncompressed_size = struct.unpack_from(">III", toc, pos + 4)
        compressed = toc[pos + 16]
        typecode = chr(toc[pos + 17])
        name = toc[pos + 18:pos + entry_size].split(b"\0", 1)[0].decode("utf-8", "replace")
        payload = data[archive_start + offset:archive_start + offset + compressed_size]
        if len(payload) != compressed_size:
            raise ValueError(f"Truncated CArchive payload: {name}")
        content = zlib.decompress(payload) if compressed else payload
        if len(content) != uncompressed_size:
            raise ValueError(f"Unpacked size mismatch for {name}: {len(content)} != {uncompressed_size}")
        target = output_dir / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
        entries.append({
            "name": name, "offset": offset, "compressed_size": compressed_size,
            "uncompressed_size": uncompressed_size, "compressed": compressed,
            "typecode": typecode, "path": str(target),
        })
        pos += entry_size

    print(f"[+] PyInstaller Python version code: {pyvers} (308 = Python 3.8)")
    print(f"[+] embedded Python library       : {pylib}")
    print(f"[+] extracted {len(entries)} entries to {output_dir}")
    return entries


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("executable", nargs="?", type=Path, default=Path("monty"))
    parser.add_argument("-o", "--output", type=Path, default=Path("pyinstaller_extracted"))
    args = parser.parse_args()
    records = extract(args.executable, args.output)
    for row in records:
        print(f"{row['name']:<45} off={row['offset']:>8} packed={row['compressed_size']:>8} unpacked={row['uncompressed_size']:>8} type={row['typecode']}")
