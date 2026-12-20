#!/usr/bin/env python3
"""Fully recover ReadmeTxt's encrypted payload.

The ransomware builds its X25519 scalar from a weak recipe:

    scalar = [2 bytes of RtlGenRandom] + [14 low bytes of MSVC rand()]
             + [16-byte MD5 of the decoded PDF filename]

``rand()`` is seeded with ``time()`` and the MD5 tail is known from the
filename, so a candidate ``time()`` value leaves only 32 * 256 = 8,192
effective scalars (X25519 clamping removes three bits of the first byte).
The scalar whose public key matches the 32-byte trailer of the payload is the
ephemeral private key.  The shared secret is ``X25519(scalar, static_pk)``
where ``static_pk`` is assembled from immediates at VA 0x4054a2..0x4054ea of
``Crypt.exe``.  ``SHA-512(shared)`` seeds a Salsa20/8 keystream (counter in
words 8-9) that XORs the 719,238-byte ciphertext into a valid PDF.

Usage:
    python recover_payload.py                     # verify the documented seed
    python recover_payload.py --scan              # search timestamp-derived seeds
    python recover_payload.py -o payload.pdf --json recovery.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import struct
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

CHALLENGE_DIR = Path(__file__).resolve().parents[2]
DEFAULT_PAYLOAD_GLOB = "source/unpacked/Readme_txt_rar/encrypted/*.encrypted"

STATIC_PUBLIC_KEY = bytes.fromhex(
    "28b8e9fa1789a67e48bf471940da1a65de0a7cac582de8948c6e99d3ddd97248"
)
DECODED_FILENAME = "DrWeb2024{VeRy_1mp0rtAnT_f1le}.pdf"
DOCUMENTED_SEED = 1728544210  # 2024-10-10 10:10:10 at UTC+03:00; matches the payload trailer

EXPECTED_SCALAR = bytes.fromhex(
    "6018f140dc63ec656fe010656652f352128e9b138591456b3c4284918a1ee8e7"
)
EXPECTED_SHARED = bytes.fromhex(
    "142b1c4d8a02e4da01d9ffb44ed766eb8a22580225453f0afec4888bddb32b24"
)
EXPECTED_SHA512 = bytes.fromhex(
    "fbb5f654406588acc7eef4d98df0d7aa9a5ad458e8d4d6211bf0c32c62e31d89"
    "5f40d44d0b45065c5f92a42281af1ee6d94e958c92b13d1b1e88c80e65db2441"
)
EXPECTED_PDF_BYTES = 719238
EXPECTED_PDF_SHA256 = "999588d0cc9e56a78028716b4ada7455ebe9d2a82fe40a7ed5c987ea5581237a"
EXPECTED_FLAG = "DrWeb2024{aNy_CryPt0_SchEmE_can_bE_Br0keN_dUe_2_wEAk_keY$,1sn'T_iT?}"


def msvc_rand_low_bytes(seed: int, count: int = 14) -> bytes:
    """The low byte of the MSVC rand() output for ``count`` draws."""
    state = seed & 0xFFFFFFFF
    out = bytearray()
    for _ in range(count):
        state = (state * 0x343FD + 0x269EC3) & 0xFFFFFFFF
        out.append(((state >> 16) & 0x7FFF) & 0xFF)
    return bytes(out)


def candidate_seeds() -> list[tuple[int, str]]:
    """Plausible time() values from the archive timestamps and timezone offsets."""
    seeds: dict[int, str] = {}
    base = datetime(2024, 10, 10, 10, 10, 10, tzinfo=timezone.utc)
    for offset in range(-12, 15):
        seeds[int((base - timedelta(hours=offset)).timestamp())] = f"payload-mtime-UTC{offset:+d}"
    extras = [
        (datetime(2024, 10, 7, 16, 41, 53, tzinfo=timezone.utc), "crypt-exe-mtime"),
        (datetime(2024, 10, 7, 13, 12, 36, tzinfo=timezone.utc), "pdf-moddate"),
        (datetime(2024, 10, 24, 12, 7, 12, tzinfo=timezone.utc), "readme-mtime"),
    ]
    for moment, label in extras:
        for offset in range(-12, 15):
            seeds[int((moment - timedelta(hours=offset)).timestamp())] = f"{label}-UTC{offset:+d}"
    return sorted(seeds.items())


def find_scalar(seed: int, target_public: bytes, md5_tail: bytes):
    """Return (scalar, public_key) for the first scalar whose public key matches."""
    from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
    from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat

    rand_bytes = msvc_rand_low_bytes(seed)
    for first in range(0, 256, 8):  # X25519 clamps the three lowest bits away
        for second in range(256):
            scalar = bytes((first, second)) + rand_bytes + md5_tail
            public = X25519PrivateKey.from_private_bytes(scalar).public_key().public_bytes(
                Encoding.Raw, PublicFormat.Raw
            )
            if public == target_public:
                return scalar, public
    return None, None


def _rotl(value: int, count: int) -> int:
    return ((value << count) | (value >> (32 - count))) & 0xFFFFFFFF


def salsa20_8_block(state: list[int]) -> list[int]:
    """One Salsa20/8 block (8 rounds) for a 16-word state."""
    x = list(state)
    for _ in range(4):
        # column round
        x[4] ^= _rotl((x[0] + x[12]) & 0xFFFFFFFF, 7)
        x[8] ^= _rotl((x[4] + x[0]) & 0xFFFFFFFF, 9)
        x[12] ^= _rotl((x[8] + x[4]) & 0xFFFFFFFF, 13)
        x[0] ^= _rotl((x[12] + x[8]) & 0xFFFFFFFF, 18)
        x[9] ^= _rotl((x[5] + x[1]) & 0xFFFFFFFF, 7)
        x[13] ^= _rotl((x[9] + x[5]) & 0xFFFFFFFF, 9)
        x[1] ^= _rotl((x[13] + x[9]) & 0xFFFFFFFF, 13)
        x[5] ^= _rotl((x[1] + x[13]) & 0xFFFFFFFF, 18)
        x[14] ^= _rotl((x[10] + x[6]) & 0xFFFFFFFF, 7)
        x[2] ^= _rotl((x[14] + x[10]) & 0xFFFFFFFF, 9)
        x[6] ^= _rotl((x[2] + x[14]) & 0xFFFFFFFF, 13)
        x[10] ^= _rotl((x[6] + x[2]) & 0xFFFFFFFF, 18)
        x[3] ^= _rotl((x[15] + x[11]) & 0xFFFFFFFF, 7)
        x[7] ^= _rotl((x[3] + x[15]) & 0xFFFFFFFF, 9)
        x[11] ^= _rotl((x[7] + x[3]) & 0xFFFFFFFF, 13)
        x[15] ^= _rotl((x[11] + x[7]) & 0xFFFFFFFF, 18)
        # row round
        x[1] ^= _rotl((x[0] + x[3]) & 0xFFFFFFFF, 7)
        x[2] ^= _rotl((x[1] + x[0]) & 0xFFFFFFFF, 9)
        x[3] ^= _rotl((x[2] + x[1]) & 0xFFFFFFFF, 13)
        x[0] ^= _rotl((x[3] + x[2]) & 0xFFFFFFFF, 18)
        x[6] ^= _rotl((x[5] + x[4]) & 0xFFFFFFFF, 7)
        x[7] ^= _rotl((x[6] + x[5]) & 0xFFFFFFFF, 9)
        x[4] ^= _rotl((x[7] + x[6]) & 0xFFFFFFFF, 13)
        x[5] ^= _rotl((x[4] + x[7]) & 0xFFFFFFFF, 18)
        x[11] ^= _rotl((x[10] + x[9]) & 0xFFFFFFFF, 7)
        x[8] ^= _rotl((x[11] + x[10]) & 0xFFFFFFFF, 9)
        x[9] ^= _rotl((x[8] + x[11]) & 0xFFFFFFFF, 13)
        x[10] ^= _rotl((x[9] + x[8]) & 0xFFFFFFFF, 18)
        x[12] ^= _rotl((x[15] + x[14]) & 0xFFFFFFFF, 7)
        x[13] ^= _rotl((x[12] + x[15]) & 0xFFFFFFFF, 9)
        x[14] ^= _rotl((x[13] + x[12]) & 0xFFFFFFFF, 13)
        x[15] ^= _rotl((x[14] + x[13]) & 0xFFFFFFFF, 18)
    return [(x[i] + state[i]) & 0xFFFFFFFF for i in range(16)]


def salsa20_8_keystream(state: list[int], length: int) -> bytes:
    """Keystream of ``length`` bytes; the 64-bit counter lives in words 8-9."""
    state = list(state)
    out = bytearray()
    while len(out) < length:
        out += struct.pack("<16I", *salsa20_8_block(state))
        counter = (state[8] | (state[9] << 32)) + 1
        state[8], state[9] = counter & 0xFFFFFFFF, (counter >> 32) & 0xFFFFFFFF
    return bytes(out[:length])


def pdf_text(pdf: Path) -> str | None:
    """Extract page text with PyMuPDF when it is installed."""
    try:
        import pymupdf
    except ImportError:
        try:
            import fitz as pymupdf  # older PyMuPDF releases
        except ImportError:
            return None
    with pymupdf.open(pdf) as document:
        return "\n".join(page.get_text() for page in document)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("payload", nargs="?", type=Path, help="encrypted payload (default: the RAR member)")
    parser.add_argument("--seed", type=int, default=None, help="time() seed to test")
    parser.add_argument("--scan", action="store_true", help="search timestamp-derived seeds")
    parser.add_argument("-o", "--output", type=Path, help="write the decrypted PDF here")
    parser.add_argument("--json", type=Path, help="write a recovery summary here")
    args = parser.parse_args()

    payload = args.payload or next(CHALLENGE_DIR.glob(DEFAULT_PAYLOAD_GLOB))
    data = payload.read_bytes()
    body, trailer = data[:-32], data[-32:]
    md5_tail = hashlib.md5(DECODED_FILENAME.encode("utf-8")).digest()

    seeds = [args.seed] if args.seed is not None else [DOCUMENTED_SEED]
    if args.scan:
        seeds = [seed for seed, _ in candidate_seeds()]
    labels = dict(candidate_seeds())

    match = None
    for seed in seeds:
        scalar, public = find_scalar(seed, trailer, md5_tail)
        if scalar is not None:
            match = (seed, scalar, public)
            break
    if match is None:
        print("[-] no scalar matched the payload trailer", file=sys.stderr)
        return 1
    seed, scalar, public = match
    assert scalar == EXPECTED_SCALAR, scalar.hex()

    from cryptography.hazmat.primitives.asymmetric.x25519 import (
        X25519PrivateKey,
        X25519PublicKey,
    )

    private = X25519PrivateKey.from_private_bytes(scalar)
    shared = private.exchange(X25519PublicKey.from_public_bytes(STATIC_PUBLIC_KEY))
    digest = hashlib.sha512(shared).digest()
    assert shared == EXPECTED_SHARED, shared.hex()
    assert digest == EXPECTED_SHA512, digest.hex()

    plaintext = bytes(a ^ b for a, b in zip(body, salsa20_8_keystream(list(struct.unpack("<16I", digest)), len(body))))
    assert len(plaintext) == EXPECTED_PDF_BYTES
    assert plaintext.startswith(b"%PDF-1.6"), plaintext[:16]
    pdf_sha = hashlib.sha256(plaintext).hexdigest()
    assert pdf_sha == EXPECTED_PDF_SHA256, pdf_sha

    flag = None
    if args.output:
        args.output.write_bytes(plaintext)
        text = pdf_text(args.output)
        if text is not None:
            assert EXPECTED_FLAG in text, text
            flag = EXPECTED_FLAG

    summary = {
        "payload": payload.name,
        "payload_bytes": len(data),
        "ciphertext_bytes": len(body),
        "trailer_public_key": trailer.hex(),
        "seed": seed,
        "seed_label": labels.get(seed, "explicit --seed"),
        "decoded_filename": DECODED_FILENAME,
        "md5_tail": md5_tail.hex(),
        "msvc_rand_low_bytes": msvc_rand_low_bytes(seed).hex(),
        "private_scalar": scalar.hex(),
        "ephemeral_public_key": public.hex(),
        "static_public_key": STATIC_PUBLIC_KEY.hex(),
        "shared_secret": shared.hex(),
        "sha512_shared_secret": digest.hex(),
        "pdf_bytes": len(plaintext),
        "pdf_sha256": pdf_sha,
        "flag": flag,
    }
    print(json.dumps(summary, indent=2))
    if args.json:
        args.json.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
        print(f"[+] wrote {args.json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
