#!/usr/bin/env python3
"""Extract the single WinZip-AES entry used by the Dr.Web CTF archive.

Usage:
    python scripts/extract_winzip_aes.py WeNeedYOU.zip drweb -o quiz.apk

Requires: cryptography
"""
from __future__ import annotations

import argparse
import hashlib
import hmac
import pathlib
import struct
import zlib

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

LOCAL_FILE_HEADER = 0x04034B50
AES_EXTRA_FIELD = 0x9901


def parse_extra_fields(blob: bytes) -> dict[int, bytes]:
    fields: dict[int, bytes] = {}
    pos = 0
    while pos < len(blob):
        if pos + 4 > len(blob):
            raise ValueError("Malformed ZIP extra-field header")
        field_id, field_len = struct.unpack_from("<HH", blob, pos)
        pos += 4
        if pos + field_len > len(blob):
            raise ValueError("Malformed ZIP extra-field payload")
        fields[field_id] = blob[pos : pos + field_len]
        pos += field_len
    return fields


def winzip_aes_ctr_decrypt(ciphertext: bytes, key: bytes) -> bytes:
    """WinZip AES-CTR uses a little-endian 32-bit counter starting at 1."""
    encryptor = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
    plaintext = bytearray(len(ciphertext))
    for offset in range(0, len(ciphertext), 16):
        counter = offset // 16 + 1
        counter_block = struct.pack("<I", counter) + b"\x00" * 12
        keystream = encryptor.update(counter_block)
        block = ciphertext[offset : offset + 16]
        plaintext[offset : offset + len(block)] = bytes(
            left ^ right for left, right in zip(block, keystream)
        )
    encryptor.finalize()
    return bytes(plaintext)


def extract(path: pathlib.Path, password: str, output: pathlib.Path) -> None:
    archive = path.read_bytes()
    if len(archive) < 30:
        raise ValueError("Input is too short to be a ZIP archive")

    (
        signature,
        version_needed,
        flags,
        compression_method,
        _mtime,
        _mdate,
        _crc32,
        compressed_size,
        uncompressed_size,
        name_len,
        extra_len,
    ) = struct.unpack_from("<IHHHHHIIIHH", archive, 0)

    if signature != LOCAL_FILE_HEADER:
        raise ValueError("The first record is not a ZIP local-file header")
    if not (flags & 0x0001):
        raise ValueError("The ZIP entry is not encrypted")
    if compression_method != 99:
        raise ValueError(
            f"Expected WinZip AES method 99, got {compression_method}"
        )

    header_end = 30 + name_len + extra_len
    filename = archive[30 : 30 + name_len].decode("utf-8", "replace")
    extra = parse_extra_fields(archive[30 + name_len : header_end])
    aes_field = extra.get(AES_EXTRA_FIELD)
    if aes_field is None or len(aes_field) != 7:
        raise ValueError("WinZip AES extra field 0x9901 is missing or malformed")

    aes_version, vendor, strength, actual_method = struct.unpack("<H2sBH", aes_field)
    if vendor != b"AE":
        raise ValueError(f"Unexpected WinZip AES vendor: {vendor!r}")
    if strength != 3:
        raise ValueError(f"This script expects AES-256 (strength 3), got {strength}")
    if actual_method != 8:
        raise ValueError(f"This script expects raw DEFLATE (method 8), got {actual_method}")

    salt_len = {1: 8, 2: 12, 3: 16}[strength]
    key_len = {1: 16, 2: 24, 3: 32}[strength]
    payload = archive[header_end : header_end + compressed_size]
    if len(payload) != compressed_size:
        raise ValueError("Truncated encrypted ZIP entry")
    if len(payload) < salt_len + 2 + 10:
        raise ValueError("Encrypted ZIP entry is too short")

    salt = payload[:salt_len]
    password_verifier = payload[salt_len : salt_len + 2]
    ciphertext = payload[salt_len + 2 : -10]
    authentication_code = payload[-10:]

    derived = hashlib.pbkdf2_hmac(
        "sha1", password.encode("utf-8"), salt, 1000, dklen=2 * key_len + 2
    )
    encryption_key = derived[:key_len]
    authentication_key = derived[key_len : 2 * key_len]
    expected_verifier = derived[2 * key_len :]

    if not hmac.compare_digest(password_verifier, expected_verifier):
        raise ValueError("Wrong password (WinZip AES password verifier mismatch)")

    expected_auth = hmac.new(authentication_key, ciphertext, hashlib.sha1).digest()[:10]
    if not hmac.compare_digest(authentication_code, expected_auth):
        raise ValueError("WinZip AES authentication failed; password or archive is invalid")

    compressed_plaintext = winzip_aes_ctr_decrypt(ciphertext, encryption_key)
    if actual_method == 8:
        result = zlib.decompress(compressed_plaintext, -15)
    else:  # Kept explicit in case the script is extended later.
        raise NotImplementedError(f"ZIP compression method {actual_method}")

    if len(result) != uncompressed_size:
        raise ValueError(
            f"Uncompressed size mismatch: expected {uncompressed_size}, got {len(result)}"
        )

    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(result)
    print(f"[+] Entry: {filename}")
    print(f"[+] AES version: {aes_version}; AES-256; DEFLATE")
    print(f"[+] Wrote: {output} ({len(result)} bytes)")
    print(f"[+] SHA-256: {hashlib.sha256(result).hexdigest()}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=pathlib.Path)
    parser.add_argument("password")
    parser.add_argument("-o", "--output", type=pathlib.Path, default=pathlib.Path("quiz.apk"))
    args = parser.parse_args()
    extract(args.archive, args.password, args.output)


if __name__ == "__main__":
    main()
