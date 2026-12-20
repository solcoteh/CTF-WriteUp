#!/usr/bin/env python3
"""Decrypt the WinZip AES entry used by the Unbeatable CTF challenge.

Usage:
    python scripts/decrypt_winzip_aes.py challenge/Unbeatable.zip drweb \
        --output challenge/unbeatable.prg

Requires:
    pip install cryptography

This intentionally implements the ZIP local-file-header path needed for this
challenge (WinZip AES-256, Deflate, one entry). It verifies both the two-byte
password verifier and the 10-byte WinZip AES authentication code.
"""

from __future__ import annotations

import argparse
import hashlib
import hmac
import struct
import sys
import zlib
from pathlib import Path

try:
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
except ImportError as exc:  # pragma: no cover - helpful CLI error
    raise SystemExit(
        "Missing dependency: cryptography\n"
        "Install it with: python -m pip install cryptography"
    ) from exc

LOCAL_FILE_HEADER = 0x04034B50
WINZIP_AES_EXTRA = 0x9901


def parse_extra_fields(extra: bytes) -> dict[int, bytes]:
    fields: dict[int, bytes] = {}
    pos = 0
    while pos < len(extra):
        if pos + 4 > len(extra):
            raise ValueError("Truncated ZIP extra field header")
        field_id, field_len = struct.unpack_from("<HH", extra, pos)
        pos += 4
        data = extra[pos : pos + field_len]
        if len(data) != field_len:
            raise ValueError("Truncated ZIP extra field data")
        fields[field_id] = data
        pos += field_len
    return fields


def aes_ctr_winzip_decrypt(ciphertext: bytes, key: bytes) -> bytes:
    """WinZip AES CTR: AES-ECB(counter), counter is a 32-bit LE integer."""
    encryptor = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
    plaintext = bytearray()
    for offset in range(0, len(ciphertext), 16):
        counter_value = offset // 16 + 1
        counter_block = counter_value.to_bytes(4, "little") + b"\x00" * 12
        keystream = encryptor.update(counter_block)
        block = ciphertext[offset : offset + 16]
        plaintext.extend(a ^ b for a, b in zip(block, keystream))
    encryptor.finalize()
    return bytes(plaintext)


def decrypt_entry(archive: bytes, password: bytes) -> tuple[str, bytes, dict[str, object]]:
    if len(archive) < 30:
        raise ValueError("File is too small to be a ZIP archive")

    (
        signature,
        version_needed,
        flags,
        zip_method,
        mod_time,
        mod_date,
        crc32_value,
        compressed_size,
        uncompressed_size,
        filename_len,
        extra_len,
    ) = struct.unpack_from("<IHHHHHIIIHH", archive, 0)

    if signature != LOCAL_FILE_HEADER:
        raise ValueError("The archive does not start with a ZIP local-file header")
    if not (flags & 0x0001):
        raise ValueError("The ZIP entry is not marked as encrypted")
    if zip_method != 99:
        raise ValueError(f"Expected WinZip AES method 99, got {zip_method}")

    cursor = 30
    filename_bytes = archive[cursor : cursor + filename_len]
    cursor += filename_len
    extra = archive[cursor : cursor + extra_len]
    cursor += extra_len
    filename = filename_bytes.decode("utf-8", errors="replace")

    fields = parse_extra_fields(extra)
    aes_extra = fields.get(WINZIP_AES_EXTRA)
    if aes_extra is None or len(aes_extra) != 7:
        raise ValueError("Missing or malformed WinZip AES extra field (0x9901)")

    aes_version, vendor, strength, real_compression = struct.unpack("<H2sBH", aes_extra)
    if vendor != b"AE":
        raise ValueError(f"Unexpected WinZip AES vendor ID: {vendor!r}")
    if strength not in (1, 2, 3):
        raise ValueError(f"Unsupported WinZip AES strength: {strength}")
    if real_compression not in (0, 8):
        raise ValueError(f"Unsupported underlying compression method: {real_compression}")

    key_lengths = {1: 16, 2: 24, 3: 32}
    salt_lengths = {1: 8, 2: 12, 3: 16}
    key_len = key_lengths[strength]
    salt_len = salt_lengths[strength]

    encrypted_payload = archive[cursor : cursor + compressed_size]
    if len(encrypted_payload) != compressed_size:
        raise ValueError("Truncated encrypted payload")
    if len(encrypted_payload) < salt_len + 2 + 10:
        raise ValueError("Encrypted payload is too short")

    salt = encrypted_payload[:salt_len]
    password_verifier = encrypted_payload[salt_len : salt_len + 2]
    ciphertext = encrypted_payload[salt_len + 2 : -10]
    authentication_code = encrypted_payload[-10:]

    # WinZip AES uses PBKDF2-HMAC-SHA1 with exactly 1000 iterations.
    derived = hashlib.pbkdf2_hmac(
        "sha1", password, salt, 1000, dklen=(2 * key_len + 2)
    )
    encryption_key = derived[:key_len]
    authentication_key = derived[key_len : 2 * key_len]
    derived_verifier = derived[2 * key_len : 2 * key_len + 2]

    if not hmac.compare_digest(password_verifier, derived_verifier):
        raise ValueError("Wrong password: WinZip AES password verifier mismatch")

    expected_auth = hmac.new(authentication_key, ciphertext, hashlib.sha1).digest()[:10]
    if not hmac.compare_digest(authentication_code, expected_auth):
        raise ValueError("WinZip AES authentication code mismatch")

    compressed_plaintext = aes_ctr_winzip_decrypt(ciphertext, encryption_key)
    if real_compression == 8:
        plaintext = zlib.decompress(compressed_plaintext, -15)
    else:
        plaintext = compressed_plaintext

    if len(plaintext) != uncompressed_size:
        raise ValueError(
            f"Uncompressed size mismatch: got {len(plaintext)}, expected {uncompressed_size}"
        )

    # WinZip AES AE-2 commonly stores CRC32 as zero; check it only when present.
    if crc32_value and (zlib.crc32(plaintext) & 0xFFFFFFFF) != crc32_value:
        raise ValueError("CRC32 mismatch")

    metadata: dict[str, object] = {
        "version_needed": version_needed,
        "flags": flags,
        "zip_method": zip_method,
        "aes_version": aes_version,
        "vendor": vendor.decode("ascii", errors="replace"),
        "strength": strength,
        "real_compression": real_compression,
        "compressed_size_in_header": compressed_size,
        "uncompressed_size": uncompressed_size,
        "salt_hex": salt.hex(),
        "password_verifier_hex": password_verifier.hex(),
        "authentication_code_hex": authentication_code.hex(),
        "ciphertext_size": len(ciphertext),
    }
    return filename, plaintext, metadata


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="Input ZIP archive")
    parser.add_argument("password", help="ZIP password")
    parser.add_argument(
        "--output", "-o", type=Path, default=Path("unbeatable.prg"),
        help="Output path (default: ./unbeatable.prg)",
    )
    args = parser.parse_args()

    try:
        filename, data, metadata = decrypt_entry(args.archive.read_bytes(), args.password.encode())
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_bytes(data)
    except (OSError, ValueError, zlib.error) as exc:
        print(f"[!] Error: {exc}", file=sys.stderr)
        return 1

    print(f"[+] Entry: {filename}")
    aes_bits = {1: 128, 2: 192, 3: 256}[int(metadata['strength'])]
    print(f"[+] AES strength: {metadata['strength']} (AES-{aes_bits})")
    print(f"[+] PBKDF2 verifier: {metadata['password_verifier_hex']} (valid)")
    print(f"[+] HMAC-SHA1-80: {metadata['authentication_code_hex']} (valid)")
    print(f"[+] Decompressed size: {len(data)} bytes")
    print(f"[+] Wrote: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
