#!/usr/bin/env python3
"""Extract the single-file WinZip AES archive used by the LeClassique challenge.

Supports WinZip AES-128/192/256 (AE-1/AE-2/AE-3 style extra field), with
traditional ZIP Store or raw-DEFLATE compression after AES decryption.

Dependency: cryptography
"""
from __future__ import annotations

import argparse
import hashlib
import hmac
import struct
import sys
import zlib
from pathlib import Path

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

LOCAL_FILE_HEADER = b"PK\x03\x04"
AES_EXTRA_ID = 0x9901


def parse_aes_extra(extra: bytes) -> tuple[int, int, int]:
    """Return (vendor_version, strength, actual_compression_method)."""
    pos = 0
    while pos + 4 <= len(extra):
        tag, size = struct.unpack_from("<HH", extra, pos)
        pos += 4
        value = extra[pos : pos + size]
        pos += size
        if tag == AES_EXTRA_ID:
            if len(value) != 7:
                raise ValueError("Invalid WinZip AES extra field length")
            version, vendor, strength, actual_method = struct.unpack("<H2sBH", value)
            if vendor != b"AE":
                raise ValueError(f"Unknown AES vendor marker: {vendor!r}")
            return version, strength, actual_method
    raise ValueError("WinZip AES extra field (0x9901) was not found")


def aes_ctr_decrypt_winzip(ciphertext: bytes, key: bytes) -> bytes:
    """WinZip AES CTR: AES-ECB keystream with a little-endian 128-bit counter."""
    encryptor = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
    out = bytearray()
    for offset in range(0, len(ciphertext), 16):
        counter = (offset // 16 + 1).to_bytes(16, "little")
        keystream = encryptor.update(counter)
        block = ciphertext[offset : offset + 16]
        out.extend(a ^ b for a, b in zip(block, keystream))
    encryptor.finalize()
    return bytes(out)


def extract_winzip_aes(archive: Path, password: str, output: Path) -> dict[str, object]:
    blob = archive.read_bytes()
    if blob[:4] != LOCAL_FILE_HEADER:
        raise ValueError("This script expects a ZIP with a local file header at offset 0")

    # Local file header: signature, version, flags, method, time/date, CRC,
    # compressed/uncompressed sizes, filename length, extra length.
    fields = struct.unpack_from("<IHHHHHIIIHH", blob, 0)
    _, version_needed, flags, method, _, _, crc32, compressed_size, uncompressed_size, name_len, extra_len = fields
    if not (flags & 0x0001):
        raise ValueError("The ZIP entry is not marked as encrypted")
    if method != 99:
        raise ValueError(f"Expected WinZip AES method 99, got {method}")

    name_start = 30
    extra_start = name_start + name_len
    data_start = extra_start + extra_len
    filename = blob[name_start:extra_start].decode("utf-8", "replace")
    extra = blob[extra_start:data_start]
    aes_version, strength, actual_method = parse_aes_extra(extra)

    key_lengths = {1: 16, 2: 24, 3: 32}
    salt_lengths = {1: 8, 2: 12, 3: 16}
    if strength not in key_lengths:
        raise ValueError(f"Unsupported WinZip AES strength: {strength}")

    key_len = key_lengths[strength]
    salt_len = salt_lengths[strength]
    encrypted_entry = blob[data_start : data_start + compressed_size]
    if len(encrypted_entry) != compressed_size:
        raise ValueError("Truncated ZIP entry data")
    if len(encrypted_entry) < salt_len + 2 + 10:
        raise ValueError("Encrypted ZIP entry is too short")

    salt = encrypted_entry[:salt_len]
    password_verifier = encrypted_entry[salt_len : salt_len + 2]
    ciphertext = encrypted_entry[salt_len + 2 : -10]
    authentication_code = encrypted_entry[-10:]

    # WinZip AES key derivation: PBKDF2-HMAC-SHA1, 1000 iterations.
    derived = hashlib.pbkdf2_hmac(
        "sha1", password.encode("utf-8"), salt, 1000, dklen=(2 * key_len + 2)
    )
    encryption_key = derived[:key_len]
    authentication_key = derived[key_len : 2 * key_len]
    expected_verifier = derived[2 * key_len :]

    if not hmac.compare_digest(password_verifier, expected_verifier):
        raise ValueError("Password verifier mismatch: incorrect password")

    calculated_auth = hmac.new(authentication_key, ciphertext, hashlib.sha1).digest()[:10]
    if not hmac.compare_digest(authentication_code, calculated_auth):
        raise ValueError("WinZip AES authentication code mismatch")

    compressed_plaintext = aes_ctr_decrypt_winzip(ciphertext, encryption_key)
    if actual_method == 8:  # Deflate
        plaintext = zlib.decompress(compressed_plaintext, -15)
    elif actual_method == 0:  # Store
        plaintext = compressed_plaintext
    else:
        raise ValueError(f"Unsupported ZIP compression method after AES: {actual_method}")

    if uncompressed_size and len(plaintext) != uncompressed_size:
        raise ValueError(
            f"Uncompressed size mismatch: expected {uncompressed_size}, got {len(plaintext)}"
        )

    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(plaintext)
    return {
        "filename": filename,
        "aes_version": aes_version,
        "aes_strength_bits": key_len * 8,
        "compression_method": actual_method,
        "compressed_size": compressed_size,
        "uncompressed_size": len(plaintext),
        "sha256": hashlib.sha256(plaintext).hexdigest(),
        "output": str(output),
        "crc32_header": crc32,
        "version_needed": version_needed,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="input WinZip AES archive")
    parser.add_argument("--password", required=True, help="archive password")
    parser.add_argument("--output", type=Path, required=True, help="output file path")
    args = parser.parse_args()
    try:
        info = extract_winzip_aes(args.archive, args.password, args.output)
    except Exception as exc:
        print(f"[!] extraction failed: {exc}", file=sys.stderr)
        return 1
    for key, value in info.items():
        print(f"{key}: {value}")
    print("[+] Password verifier and AES authentication tag both passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
