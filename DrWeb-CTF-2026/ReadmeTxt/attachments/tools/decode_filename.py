#!/usr/bin/env python3
"""Decode the challenge's custom-Base64 + table-seeded RC4-like filename."""
from __future__ import annotations
import argparse
import base64
from pathlib import Path

CUSTOM_ALPHABET_OFFSET = 0x2FEE8
SBOX_OFFSET = 0x2FF50
CUSTOM_ALPHABET_LEN = 64
SBOX_LEN = 256
STANDARD_ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
DEFAULT_ENCODED = "pQo1eyYCrZfv0ndQhPPDSBqLStF39GKaO2RzHPVa-QWkW0=="


def transform(data: bytes, initial_sbox: bytes) -> bytes:
    if len(initial_sbox) != 256:
        raise ValueError("S-box must be exactly 256 bytes")
    s = list(initial_sbox)
    i = 0
    j = 0
    out = bytearray()
    for value in data:
        i = (i + 1) & 0xFF
        si = s[i]
        j = (j + si) & 0xFF
        sj = s[j]
        s[i], s[j] = sj, si
        key_byte = s[(si + sj) & 0xFF]
        out.append(value ^ key_byte)
    return bytes(out)


def custom_b64decode(text: str, alphabet: str) -> bytes:
    if len(alphabet) != 64 or len(set(alphabet)) != 64:
        raise ValueError("Invalid custom Base64 alphabet")
    to_standard = str.maketrans(alphabet, STANDARD_ALPHABET)
    return base64.b64decode(text.translate(to_standard), validate=True)


def custom_b64encode(data: bytes, alphabet: str) -> str:
    from_standard = str.maketrans(STANDARD_ALPHABET, alphabet)
    return base64.b64encode(data).decode("ascii").translate(from_standard)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("crypt_exe", type=Path, help="extracted Crypt.exe")
    ap.add_argument("--encoded", default=DEFAULT_ENCODED, help="Base64 part of encrypted filename (without .encrypted)")
    ap.add_argument("--roundtrip", action="store_true", help="re-encode the recovered name and compare")
    args = ap.parse_args()

    image = args.crypt_exe.read_bytes()
    if image[:2] != b"MZ":
        raise SystemExit("Input does not have an MZ header")
    alphabet = image[CUSTOM_ALPHABET_OFFSET:CUSTOM_ALPHABET_OFFSET + CUSTOM_ALPHABET_LEN].decode("ascii")
    sbox = image[SBOX_OFFSET:SBOX_OFFSET + SBOX_LEN]
    if len(alphabet) != 64 or len(sbox) != 256:
        raise SystemExit("PE data offsets are outside the file; wrong sample or changed layout")

    ciphertext = custom_b64decode(args.encoded, alphabet)
    plaintext = transform(ciphertext, sbox).decode("utf-8")
    print(plaintext)

    if args.roundtrip:
        reciphered = transform(plaintext.encode("utf-8"), sbox)
        encoded_again = custom_b64encode(reciphered, alphabet)
        ok = encoded_again == args.encoded
        print(f"round-trip: {'MATCH' if ok else 'MISMATCH'}")
        if not ok:
            print(f"re-encoded: {encoded_again}")
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
