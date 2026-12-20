#!/usr/bin/env python3
"""Extract WinZip AES-encrypted ZIP archives (AES-256 / AE-2 supported).

This small extractor is included because some builds of Info-ZIP `unzip`
report that the archive needs PK compatibility 5.1 and cannot decrypt it.
Requires: pip install -r requirements.txt

Example:
  python extract_winzip_aes.py input/SmallMac.zip -o extracted --password drweb
  # Or omit --password to be prompted securely.
"""

from __future__ import annotations

import argparse
import getpass
import hashlib
import hmac
import struct
import sys
import zlib
from pathlib import Path
from zipfile import ZipFile

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

LOCAL_FILE_HEADER = 0x04034B50
AES_EXTRA_FIELD = 0x9901


def parse_aes_extra(extra: bytes):
    """Return (aes_version, vendor, strength, real_compression_method)."""
    pos = 0
    while pos + 4 <= len(extra):
        field_id, field_len = struct.unpack_from("<HH", extra, pos)
        pos += 4
        field = extra[pos : pos + field_len]
        pos += field_len
        if field_id == AES_EXTRA_FIELD:
            if len(field) != 7:
                raise ValueError("Malformed WinZip AES extra field")
            version, vendor, strength, real_method = struct.unpack("<H2sBH", field)
            if vendor != b"AE":
                raise ValueError(f"Unexpected AES vendor marker: {vendor!r}")
            return version, vendor, strength, real_method
    return None


def decrypt_winzip_aes(payload: bytes, password: bytes, strength: int) -> bytes:
    """Decrypt the WinZip AES payload and verify its 10-byte authentication code."""
    salt_lengths = {1: 8, 2: 12, 3: 16}
    key_lengths = {1: 16, 2: 24, 3: 32}
    if strength not in salt_lengths:
        raise ValueError(f"Unsupported WinZip AES strength: {strength}")

    salt_len = salt_lengths[strength]
    key_len = key_lengths[strength]
    if len(payload) < salt_len + 2 + 10:
        raise ValueError("Encrypted member is too short")

    salt = payload[:salt_len]
    password_verifier = payload[salt_len : salt_len + 2]
    ciphertext = payload[salt_len + 2 : -10]
    auth_code = payload[-10:]

    # WinZip AES key derivation: PBKDF2-HMAC-SHA1, 1000 iterations.
    derived = hashlib.pbkdf2_hmac("sha1", password, salt, 1000, dklen=2 * key_len + 2)
    encryption_key = derived[:key_len]
    authentication_key = derived[key_len : 2 * key_len]
    expected_verifier = derived[2 * key_len :]

    if not hmac.compare_digest(password_verifier, expected_verifier):
        raise ValueError("Password verification failed (wrong password?)")
    expected_auth = hmac.new(authentication_key, ciphertext, hashlib.sha1).digest()[:10]
    if not hmac.compare_digest(auth_code, expected_auth):
        raise ValueError("WinZip AES authentication check failed")

    # WinZip AES-CTR uses AES-ECB(counter_le128), with counter starting at 1.
    encryptor = Cipher(algorithms.AES(encryption_key), modes.ECB()).encryptor()
    plaintext_parts = []
    counter = 1
    for offset in range(0, len(ciphertext), 16):
        counter_block = counter.to_bytes(16, "little")
        keystream = encryptor.update(counter_block)
        block = ciphertext[offset : offset + 16]
        plaintext_parts.append(bytes(a ^ b for a, b in zip(block, keystream)))
        counter += 1
    encryptor.finalize()
    return b"".join(plaintext_parts)


def decompress_member(data: bytes, method: int) -> bytes:
    if method == 0:  # stored
        return data
    if method == 8:  # raw DEFLATE stream
        return zlib.decompress(data, -15)
    raise ValueError(f"Unsupported ZIP compression method: {method}")


def safe_target(root: Path, member_name: str) -> Path:
    root_resolved = root.resolve()
    target = (root / member_name).resolve()
    if target != root_resolved and root_resolved not in target.parents:
        raise ValueError(f"Unsafe path in ZIP member: {member_name!r}")
    return target


def extract_archive(archive: Path, output_dir: Path, password: bytes) -> None:
    raw_archive = archive.read_bytes()
    output_dir.mkdir(parents=True, exist_ok=True)

    with ZipFile(archive) as zf:
        for info in zf.infolist():
            target = safe_target(output_dir, info.filename)
            if info.is_dir():
                target.mkdir(parents=True, exist_ok=True)
                print(f"[dir]  {info.filename}")
                continue

            offset = info.header_offset
            fields = struct.unpack_from("<IHHHHHIIIHH", raw_archive, offset)
            signature, _version, flags, local_method, _time, _date, _crc, _csize, _usize, name_len, extra_len = fields
            if signature != LOCAL_FILE_HEADER:
                raise ValueError(f"Invalid local header for {info.filename}")

            data_start = offset + 30 + name_len + extra_len
            local_extra = raw_archive[offset + 30 + name_len : data_start]
            payload = raw_archive[data_start : data_start + info.compress_size]

            if flags & 0x1:
                aes_info = parse_aes_extra(local_extra)
                if aes_info is None:
                    raise ValueError(f"Encrypted member lacks WinZip AES metadata: {info.filename}")
                _aes_version, _vendor, strength, real_method = aes_info
                compressed = decrypt_winzip_aes(payload, password, strength)
                plaintext = decompress_member(compressed, real_method)
            else:
                plaintext = decompress_member(payload, local_method)

            if len(plaintext) != info.file_size:
                raise ValueError(
                    f"Size mismatch for {info.filename}: expected {info.file_size}, got {len(plaintext)}"
                )
            # AE-2 commonly stores CRC=0; when a CRC is present, validate it.
            if info.CRC and (zlib.crc32(plaintext) & 0xFFFFFFFF) != info.CRC:
                raise ValueError(f"CRC mismatch for {info.filename}")

            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(plaintext)
            print(f"[file] {info.filename} ({len(plaintext)} bytes)")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="input ZIP archive")
    parser.add_argument("-o", "--output", type=Path, default=Path("extracted"), help="output directory")
    parser.add_argument("--password", help="ZIP password (omit to enter it using a hidden prompt)")
    args = parser.parse_args()

    if not args.archive.is_file():
        parser.error(f"archive does not exist: {args.archive}")
    password_text = args.password if args.password is not None else getpass.getpass("ZIP password: ")
    try:
        extract_archive(args.archive, args.output, password_text.encode("utf-8"))
    except Exception as exc:
        print(f"[!] Extraction failed: {exc}", file=sys.stderr)
        return 1
    print(f"[+] Extracted to: {args.output.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
