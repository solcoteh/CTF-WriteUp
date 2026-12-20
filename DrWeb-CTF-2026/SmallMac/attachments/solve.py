#!/usr/bin/env python3
"""Offline decryption/verification for the SmallMac CTF challenge.

The script reproduces both authenticated-decryption paths found in the
Mach-O executable: AES-GCM (decoy) and ChaCha20-Poly1305 (real flag).
Requires: pip install -r requirements.txt
"""

from __future__ import annotations

import argparse
import hashlib
import sys

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

# Candidate seed found in the executable. Its SHA-256 digest is the 32-byte key.
DEFAULT_SEED = b"NotFlag{from_DrWeb_with_love}"

# AES-GCM branch: this decrypts to an intentional false flag.
AES_NONCE = b"uint64_const"  # 12 bytes
AES_CIPHERTEXT = bytes.fromhex(
    "311a70d1f2ec7e83c6b56b1418500409"
    "f74581657ae6399fcb0afa100a46259b"
    "484723c2d7eedd43"
)
AES_TAG = bytes.fromhex("6a73fca12d69e8852c89e95b6d35db0b")

# ChaCha20-Poly1305 branch: this decrypts to the actual challenge flag.
CHACHA_NONCE = b"int128_const"  # 12 bytes
CHACHA_CIPHERTEXT = bytes.fromhex(
    "7dfef6cb99642e5e26447dd64a448224"
    "ea759af3aaf0c70e0d84387d13"
)
CHACHA_TAG = bytes.fromhex("311699c71778094e5e33a6b00c3ff0b7")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--seed",
        default=DEFAULT_SEED.decode("ascii"),
        help="ASCII seed whose SHA-256 digest is used as the symmetric key",
    )
    args = parser.parse_args()

    try:
        seed = args.seed.encode("ascii")
    except UnicodeEncodeError:
        parser.error("--seed must contain ASCII characters")

    key = hashlib.sha256(seed).digest()
    print(f"[+] Seed       : {seed.decode('ascii')}")
    print(f"[+] SHA-256 key: {key.hex()}")
    print()

    try:
        decoy = AESGCM(key).decrypt(AES_NONCE, AES_CIPHERTEXT + AES_TAG, None)
        print("[+] AES-GCM plaintext (decoy):")
        print(decoy.decode("utf-8"))
    except InvalidTag:
        print("[-] AES-GCM authentication failed: seed/nonce/data/tag mismatch", file=sys.stderr)
        return 1

    try:
        flag = ChaCha20Poly1305(key).decrypt(
            CHACHA_NONCE, CHACHA_CIPHERTEXT + CHACHA_TAG, None
        )
        flag_text = flag.decode("utf-8")
        print()
        print("[+] ChaCha20-Poly1305 plaintext (real flag):")
        print(flag_text)
        if not (flag_text.startswith("DrWeb2024{") and flag_text.endswith("}")):
            print("[!] Decryption succeeded, but the plaintext does not match the expected flag format.")
            return 2
    except InvalidTag:
        print("[-] ChaCha20-Poly1305 authentication failed: seed/nonce/data/tag mismatch", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
