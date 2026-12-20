#!/usr/bin/env python3
"""Challenge-specific extractor for MePoem.7z.

The archive uses 7z AES-256 (SHA-256 password KDF) followed by LZMA2.
This script validates the 7z header CRCs and the extracted file CRC32.

Dependency: cryptography (see requirements.txt).
"""
from __future__ import annotations

import argparse
import hashlib
import lzma
import struct
import zlib
from pathlib import Path

SIGNATURE = b"7z\xbc\xaf\'\x1c"
HEADER_SIZE = 32
PACKED_OFFSET = 32
PACKED_SIZE = 6032
AES_UNPACKED_SIZE = 6018
UNPACKED_SIZE = 43639
EXPECTED_SCRIPT_CRC32 = 0x7DDBC2BA
AES_PROPERTIES = bytes.fromhex(
    "53 0f 4e 17 9e 30 84 fe 23 ae f4 af e2 30 f5 56 40 5e"
)
LZMA2_PROPERTY = 7


def derive_7z_key(password: str, salt: bytes, cycles_power: int) -> bytes:
    """Derive the 256-bit 7z AES key from a UTF-16LE password."""
    if not 0 <= cycles_power <= 24:
        raise ValueError(f"Unexpected 7z AES cycles power: {cycles_power}")

    password_bytes = password.encode("utf-16le")
    digest = hashlib.sha256()
    for counter in range(1 << cycles_power):
        digest.update(salt)
        digest.update(password_bytes)
        digest.update(struct.pack("<Q", counter))
    return digest.digest()


def extract_script(archive_path: Path, password: str) -> bytes:
    raw = archive_path.read_bytes()
    if raw[:6] != SIGNATURE:
        raise ValueError("Input is not the expected 7z archive")
    if len(raw) < HEADER_SIZE:
        raise ValueError("Archive is truncated")

    # 7z StartHeader: next-header offset, size and CRC32.
    next_offset, next_size, next_crc = struct.unpack_from("<QQI", raw, 12)
    start_header_crc = struct.unpack_from("<I", raw, 8)[0]
    if zlib.crc32(raw[12:32]) & 0xFFFFFFFF != start_header_crc:
        raise ValueError("7z start-header CRC32 mismatch")

    next_start = HEADER_SIZE + next_offset
    next_header = raw[next_start : next_start + next_size]
    if len(next_header) != next_size:
        raise ValueError("7z next header is truncated")
    if zlib.crc32(next_header) & 0xFFFFFFFF != next_crc:
        raise ValueError("7z next-header CRC32 mismatch")

    packed = raw[PACKED_OFFSET : PACKED_OFFSET + PACKED_SIZE]
    if len(packed) != PACKED_SIZE:
        raise ValueError("Packed stream is truncated")

    # AES coder properties: first byte stores KDF cycles; second byte stores
    # salt/IV sizes. For this archive: salt length = 0, IV length = 16.
    cycles_power = AES_PROPERTIES[0] & 0x3F
    salt_size = AES_PROPERTIES[1] >> 4
    iv_size = (AES_PROPERTIES[1] & 0x0F) + 1
    salt = AES_PROPERTIES[2 : 2 + salt_size]
    iv_start = 2 + salt_size
    iv = AES_PROPERTIES[iv_start : iv_start + iv_size].ljust(16, b"\x00")
    if len(iv) != 16:
        raise ValueError("Invalid AES IV length")

    key = derive_7z_key(password, salt, cycles_power)

    try:
        from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    except ImportError as exc:
        raise SystemExit(
            "Missing dependency. Install it with: python -m pip install -r requirements.txt"
        ) from exc

    decryptor = Cipher(algorithms.AES(key), modes.CBC(iv)).decryptor()
    compressed = decryptor.update(packed) + decryptor.finalize()
    compressed = compressed[:AES_UNPACKED_SIZE]  # remove the final AES block padding

    # LZMA2 property 7 -> dictionary size (2 | (7 & 1)) << (7 // 2 + 11) = 49152.
    dictionary_size = (2 | (LZMA2_PROPERTY & 1)) << (LZMA2_PROPERTY // 2 + 11)
    script = lzma.decompress(
        compressed,
        format=lzma.FORMAT_RAW,
        filters=[{"id": lzma.FILTER_LZMA2, "dict_size": dictionary_size}],
    )

    if len(script) != UNPACKED_SIZE:
        raise ValueError(f"Unexpected output size: {len(script)} bytes")
    actual_crc = zlib.crc32(script) & 0xFFFFFFFF
    if actual_crc != EXPECTED_SCRIPT_CRC32:
        raise ValueError(
            f"Extracted file CRC32 mismatch: {actual_crc:08x} != {EXPECTED_SCRIPT_CRC32:08x}"
        )
    return script


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract script.txt from MePoem.7z")
    parser.add_argument("archive", nargs="?", type=Path, default=Path("MePoem.7z"))
    parser.add_argument("-p", "--password", default="drweb")
    parser.add_argument("-o", "--output", type=Path, default=Path("script.txt"))
    args = parser.parse_args()

    script = extract_script(args.archive, args.password)
    args.output.write_bytes(script)
    print(f"[+] Extracted: {args.output} ({len(script)} bytes)")
    print(f"[+] CRC32: {zlib.crc32(script) & 0xFFFFFFFF:08x}")


if __name__ == "__main__":
    main()
