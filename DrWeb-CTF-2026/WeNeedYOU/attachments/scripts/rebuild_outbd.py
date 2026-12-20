#!/usr/bin/env python3
"""Rebuild outBd.db from quiz.apk/assets/wtf1.db.

The 64-byte repeating XOR key is recovered with the known SQLite header.
The native StartKek routine then restores two zero-filled gaps.

Usage:
    python scripts/rebuild_outbd.py input/quiz.apk \
        -o output/outBd.db --key-output output/effective_key.bin
"""
from __future__ import annotations

import argparse
import hashlib
import pathlib
import sqlite3
import zipfile

# First 64 bytes of the restored SQLite 3 database header.
# Page size = 4096; the remaining header fields are those observed in the
# restored database and follow the SQLite database-file format.
SQLITE_HEADER_64 = bytes.fromhex(
    "53514c69746520666f726d6174203300"
    "10000101004020200000000600000007"
    "00000000000000000000000100000004"
    "00000000000000000000000100000000"
)

# Constants recovered from liblastLib.so / MyReceiver3_StartKek.
XOR_KEY_LENGTH = 0x40
FIRST_CHUNK_END = 0x70       # 112 bytes
SECOND_CHUNK_END = 0x1190    # 4496 bytes from start of the compact asset
ZERO_GAP_1 = 0xE80           # 3712 bytes
ZERO_GAP_2 = 0xFD0           # 4048 bytes


def rebuild(apk_path: pathlib.Path, output_path: pathlib.Path, key_path: pathlib.Path) -> None:
    with zipfile.ZipFile(apk_path) as apk:
        try:
            encrypted_asset = apk.read("assets/wtf1.db")
        except KeyError as exc:
            raise SystemExit("assets/wtf1.db was not found inside the APK") from exc

    if len(SQLITE_HEADER_64) != XOR_KEY_LENGTH:
        raise AssertionError("Known SQLite header must be exactly 64 bytes")
    if len(encrypted_asset) < SECOND_CHUNK_END:
        raise ValueError("wtf1.db is shorter than the native routine's split offset")

    # Native code indexes the key with i & 0x3f, i.e. key[i % 64].
    # SQLite's first 64 header bytes are known, so C = P XOR K gives K = C XOR P.
    key = bytes(a ^ b for a, b in zip(encrypted_asset[:XOR_KEY_LENGTH], SQLITE_HEADER_64))
    xored = bytes(value ^ key[index & 0x3F] for index, value in enumerate(encrypted_asset))

    # Reproduce the three source ranges and the two zero-initialized buffers
    # allocated by native StartKek:
    #   source[0:0x70] + 0xe80 zero bytes
    #   + source[0x70:0x1190] + 0xfd0 zero bytes
    #   + source[0x1190:]
    restored = (
        xored[:FIRST_CHUNK_END]
        + b"\x00" * ZERO_GAP_1
        + xored[FIRST_CHUNK_END:SECOND_CHUNK_END]
        + b"\x00" * ZERO_GAP_2
        + xored[SECOND_CHUNK_END:]
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    key_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(restored)
    key_path.write_bytes(key)

    with sqlite3.connect(output_path) as db:
        integrity = db.execute("PRAGMA integrity_check").fetchone()[0]
        if integrity != "ok":
            raise ValueError(f"SQLite integrity check failed: {integrity}")
        table_count = db.execute("SELECT COUNT(*) FROM random_table").fetchone()[0]

    print(f"[+] Source asset size: {len(encrypted_asset)} bytes")
    print(f"[+] Recovered XOR key ({len(key)} bytes): {key.hex()}")
    print(f"[+] Key SHA-256: {hashlib.sha256(key).hexdigest()}")
    print(f"[+] Restored DB: {output_path} ({len(restored)} bytes)")
    print(f"[+] SQLite integrity_check: {integrity}")
    print(f"[+] random_table records: {table_count}")
    print(f"[+] DB SHA-256: {hashlib.sha256(restored).hexdigest()}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("apk", type=pathlib.Path)
    parser.add_argument("-o", "--output", type=pathlib.Path, default=pathlib.Path("outBd.db"))
    parser.add_argument("--key-output", type=pathlib.Path, default=pathlib.Path("effective_key.bin"))
    args = parser.parse_args()
    rebuild(args.apk, args.output, args.key_output)


if __name__ == "__main__":
    main()
