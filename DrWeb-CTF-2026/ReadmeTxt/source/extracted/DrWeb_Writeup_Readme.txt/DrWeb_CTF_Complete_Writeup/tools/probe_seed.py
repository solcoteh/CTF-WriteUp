#!/usr/bin/env python3
"""Test a candidate time() seed against the 32-byte X25519 trailer.

This is an experimental key-reconstruction helper. It does not decrypt the
payload by itself. A seed match is required before proceeding to ECDH/SHA-512/
Salsa20/8. The default MD5 input is the RC4-like-transformed filename bytes.
"""
from __future__ import annotations
import argparse
import base64
import hashlib
from pathlib import Path

from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey, X25519PublicKey
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat

CUSTOM_ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ+-"
STANDARD_ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
DEFAULT_ENCODED = "pQo1eyYCrZfv0ndQhPPDSBqLStF39GKaO2RzHPVa-QWkW0=="
DEFAULT_EPHEMERAL = "d2a472655bb1728f1cc24012d4ab72e876c2d7c4e2bb2faa9bfc444fd2e65016"
DEFAULT_STATIC = "28b8e9fa1789a67e48bf471940da1a65de0a7cac582de8948c6e99d3ddd97248"


def msvc_rand_low_bytes(seed: int, count: int = 14) -> bytes:
    state = seed & 0xFFFFFFFF
    out = bytearray()
    for _ in range(count):
        state = (state * 0x343FD + 0x269EC3) & 0xFFFFFFFF
        rand_value = (state >> 16) & 0x7FFF
        out.append(rand_value & 0xFF)
    return bytes(out)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", required=True, type=lambda x: int(x, 0), help="candidate Unix time() value (decimal or 0x-prefixed hex)")
    ap.add_argument("--payload", type=Path, help="optional encrypted payload; its final 32 bytes are used as ephemeral public key")
    ap.add_argument("--encoded-name", default=DEFAULT_ENCODED)
    ap.add_argument("--ephemeral-public-key", default=DEFAULT_EPHEMERAL)
    ap.add_argument("--static-public-key", default=DEFAULT_STATIC)
    ap.add_argument("--hash-mode", choices=("raw-cipher", "encoded-name", "decoded-name"), default="raw-cipher")
    ap.add_argument("--decoded-name", default="DrWeb2024{VeRy_1mp0rtAnT_f1le}.pdf")
    args = ap.parse_args()

    if args.payload:
        args.ephemeral_public_key = args.payload.read_bytes()[-32:].hex()
    target = bytes.fromhex(args.ephemeral_public_key)
    static_public = bytes.fromhex(args.static_public_key)
    if len(target) != 32 or len(static_public) != 32:
        raise SystemExit("X25519 public keys must be 32 bytes")

    encoded_bytes = args.encoded_name.encode("ascii")
    custom_to_std = str.maketrans(CUSTOM_ALPHABET, STANDARD_ALPHABET)
    raw_cipher = base64.b64decode(args.encoded_name.translate(custom_to_std), validate=True)
    if args.hash_mode == "raw-cipher":
        hash_input = raw_cipher
    elif args.hash_mode == "encoded-name":
        hash_input = encoded_bytes
    else:
        hash_input = args.decoded_name.encode("utf-8")
    md5_tail = hashlib.md5(hash_input).digest()
    rand_bytes = msvc_rand_low_bytes(args.seed)

    print(f"seed: {args.seed} (0x{args.seed & 0xffffffff:08x})")
    print(f"hash mode: {args.hash_mode}")
    print(f"MD5 tail: {md5_tail.hex()}")
    print(f"MSVC rand bytes: {rand_bytes.hex()}")
    print("testing 32 * 256 = 8192 effective scalar candidates ...")

    for first in range(0, 256, 8):  # X25519 clamps away the lowest 3 bits
        for second in range(256):
            scalar = bytes((first, second)) + rand_bytes + md5_tail
            private = X25519PrivateKey.from_private_bytes(scalar)
            public = private.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw)
            if public == target:
                shared = private.exchange(X25519PublicKey.from_public_bytes(static_public))
                derived = hashlib.sha512(shared).digest()
                print("[MATCH] ephemeral public key matched")
                print(f"private scalar: {scalar.hex()}")
                print(f"shared secret: {shared.hex()}")
                print(f"SHA-512(shared secret): {derived.hex()}")
                print("This confirms the candidate key material; it is not a full file decrypt routine.")
                return 0

    print("[NO MATCH] This seed/hash-input combination did not produce the trailer public key.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
