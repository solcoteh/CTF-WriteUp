#!/usr/bin/env python3
"""Decrypt this challenge's encrypted 7z stream and recover the ELF `monty`."""
from __future__ import annotations
import argparse
import hashlib
import lzma
import struct
import zlib
from pathlib import Path

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def read_7z_uint(data: bytes, pos: int) -> tuple[int, int]:
    """Read a 7z variable-length unsigned integer; return (value, next_pos)."""
    first = data[pos]
    mask = 0x80
    value = 0
    extra = 0
    while first & mask:
        value |= data[pos + 1 + extra] << (8 * extra)
        extra += 1
        mask >>= 1
    value |= (first & (mask * 2 - 1)) << (8 * extra)
    return value, pos + extra + 1


def derive_7z_aes_key(password: str, props: bytes) -> tuple[bytes, bytes, int]:
    first, second = props[:2]
    cycles = first & 0x3F
    salt_size = ((first >> 7) & 1) + (second >> 4)
    iv_size = ((first >> 6) & 1) + (second & 0x0F)
    salt = props[2:2 + salt_size]
    iv = props[2 + salt_size:2 + salt_size + iv_size].ljust(16, b"\0")[:16]

    password_bytes = password.encode("utf-16le")
    digest = hashlib.sha256()
    counter = bytearray(8)
    for i in range(1 << cycles):
        digest.update(salt)
        digest.update(password_bytes)
        digest.update(counter)
        n = i + 1
        for j in range(8):
            counter[j] = n & 0xFF
            n >>= 8
    return digest.digest(), iv, cycles


def decrypt_challenge(archive: Path, password: str, output: Path) -> None:
    raw = archive.read_bytes()
    if raw[:6] != b"7z\xBC\xAF'\x1C":
        raise ValueError("Not a 7z archive")

    next_offset, next_size = struct.unpack_from("<QQ", raw, 12)
    header = raw[32 + next_offset:32 + next_offset + next_size]
    if zlib.crc32(header) & 0xFFFFFFFF != struct.unpack_from("<I", raw, 28)[0]:
        raise ValueError("7z next-header CRC mismatch")

    # This challenge has one packed stream at PackPos=0.
    if header[:6] != bytes([0x01, 0x04, 0x06, 0x00, 0x01, 0x09]):
        raise ValueError("Unexpected 7z header layout for this challenge")
    pack_size, _ = read_7z_uint(header, 6)

    # Folder coder metadata: AES-256-CBC followed by LZMA2.
    aes_props = header[0x16:0x28]
    lzma2_property = header[0x2B]
    aes_output_size, _ = read_7z_uint(header, 0x2F)
    final_size, _ = read_7z_uint(header, 0x33)
    expected_crc = struct.unpack_from("<I", header, 0x3B)[0]

    key, iv, cycles = derive_7z_aes_key(password, aes_props)
    encrypted = raw[32:32 + pack_size]
    if len(encrypted) % 16:
        raise ValueError("AES-CBC packed stream is not block-aligned")
    decryptor = Cipher(algorithms.AES(key), modes.CBC(iv)).decryptor()
    decrypted = decryptor.update(encrypted) + decryptor.finalize()
    compressed = decrypted[:aes_output_size]

    dictionary_size = (2 | (lzma2_property & 1)) << ((lzma2_property >> 1) + 11)
    elf = lzma.decompress(
        compressed,
        format=lzma.FORMAT_RAW,
        filters=[{"id": lzma.FILTER_LZMA2, "dict_size": dictionary_size}],
    )
    if len(elf) != final_size:
        raise ValueError(f"Unpacked size mismatch: {len(elf)} != {final_size}")
    actual_crc = zlib.crc32(elf) & 0xFFFFFFFF
    if actual_crc != expected_crc:
        raise ValueError(f"CRC mismatch: {actual_crc:08x} != {expected_crc:08x}")

    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(elf)
    print(f"[+] password       : {password}")
    print(f"[+] AES cycles     : 2^{cycles}")
    print(f"[+] packed size    : {pack_size}")
    print(f"[+] unpacked size  : {len(elf)}")
    print(f"[+] CRC32          : {actual_crc:08x}")
    print(f"[+] wrote          : {output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", nargs="?", type=Path, default=Path("WhoFramedMontyPython.7z"))
    parser.add_argument("-p", "--password", default="drweb")
    parser.add_argument("-o", "--output", type=Path, default=Path("monty"))
    args = parser.parse_args()
    decrypt_challenge(args.archive, args.password, args.output)
