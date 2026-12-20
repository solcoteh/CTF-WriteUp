#!/usr/bin/env python3
"""Decrypt the Godot 4.3 PCK directory and extract its 88 files."""
from __future__ import annotations
import argparse, hashlib, struct
from pathlib import Path, PurePosixPath
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

PCK_KEY_HEX = "ecbb01ac54f2cdf7eb22c2c9545c3c8a061b5ac049a8d8e1634293f84431d7fd"


def u32(data: bytes, off: int) -> int:
    return struct.unpack_from("<I", data, off)[0]

def u64(data: bytes, off: int) -> int:
    return struct.unpack_from("<Q", data, off)[0]

def extract(pck_path: Path, out_dir: Path, key_hex: str = PCK_KEY_HEX) -> None:
    data = pck_path.read_bytes()
    if data[:4] != b"GDPC":
        raise ValueError("not a Godot PCK (missing GDPC magic)")
    pack_version = u32(data, 4)
    major, minor, patch = struct.unpack_from("<III", data, 8)
    flags = u32(data, 20)
    file_base = u64(data, 24)
    if pack_version != 2 or (major, minor) != (4, 3):
        raise ValueError(f"unexpected PCK version: format={pack_version}, engine={major}.{minor}.{patch}")
    if not (flags & 1):
        raise ValueError("this PCK does not have the encrypted-directory flag")

    file_count = u32(data, 0x60)
    expected_md5 = data[0x64:0x74]
    plain_len = u64(data, 0x74)
    iv = data[0x7C:0x8C]
    cipher_len = (plain_len + 15) & ~15
    ciphertext = data[0x8C:0x8C + cipher_len]
    if len(ciphertext) != cipher_len:
        raise ValueError("truncated encrypted PCK directory")

    key = bytes.fromhex(key_hex)
    if len(key) != 32:
        raise ValueError("PCK key must be exactly 32 bytes (64 hex chars)")
    dec = Cipher(algorithms.AES(key), modes.CFB(iv)).decryptor()
    directory = (dec.update(ciphertext) + dec.finalize())[:plain_len]
    actual_md5 = hashlib.md5(directory).digest()
    if actual_md5 != expected_md5:
        raise ValueError(f"directory MD5 mismatch: {actual_md5.hex()} != {expected_md5.hex()}")

    out_dir.mkdir(parents=True, exist_ok=True)
    pos = 0
    extracted = 0
    for index in range(file_count):
        if pos + 4 > len(directory):
            raise ValueError(f"directory ended before entry {index}")
        path_len = u32(directory, pos); pos += 4
        if path_len > 4096 or pos + path_len + 36 > len(directory):
            raise ValueError(f"invalid path length {path_len} at entry {index}")
        raw_path = directory[pos:pos + path_len]; pos += path_len
        path = raw_path.rstrip(b"\0").decode("utf-8")
        rel = path.removeprefix("res://")
        pure = PurePosixPath(rel)
        if pure.is_absolute() or ".." in pure.parts:
            raise ValueError(f"unsafe PCK path: {path!r}")
        offset = u64(directory, pos); size = u64(directory, pos + 8); pos += 16
        expected_file_md5 = directory[pos:pos + 16]; pos += 16
        file_flags = u32(directory, pos); pos += 4
        if file_flags & 1:
            raise ValueError(f"per-file encrypted resource not handled by this script: {path}")
        start = file_base + offset
        content = data[start:start + size]
        if len(content) != size:
            raise ValueError(f"truncated file data for {path}")
        actual_file_md5 = hashlib.md5(content).digest()
        if actual_file_md5 != expected_file_md5:
            raise ValueError(f"file MD5 mismatch for {path}: {actual_file_md5.hex()} != {expected_file_md5.hex()}")
        target = out_dir.joinpath(*pure.parts)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
        extracted += 1
        print(f"OK {path} ({size:,} bytes)")

    if pos != len(directory):
        raise ValueError(f"directory parse ended at {pos}, expected {len(directory)}")
    print(f"Extracted {extracted}/{file_count} files; directory MD5={actual_md5.hex()}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pck", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--key", default=PCK_KEY_HEX)
    args = ap.parse_args()
    extract(args.pck, args.out, args.key)

if __name__ == "__main__":
    main()
