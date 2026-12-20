#!/usr/bin/env python3
"""
Reproduce the custom Salsa20/20 decryption in the SPARC V9 challenge binary.
The 20234 argument validates the 16-byte passphrase; the passphrase is also
used as the 16-byte Salsa state constant string.
"""
from pathlib import Path
import argparse
import struct

KEY = b"GKDtLk5rSrbUtL0Rqsda2en9lwySMSDn"
PASSWORD = b"sparkling-water!"
NUMBER = 20234
CHECK_OFF = 0x29B0
CIPHERTEXT_OFF = 0x29E0
CIPHERTEXT_LEN = 64

MASK32 = 0xFFFFFFFF

def rol32(value: int, count: int) -> int:
    value &= MASK32
    return ((value << count) & MASK32) | (value >> (32 - count))

def quarter_round(x, a, b, d, e):
    # Salsa quarter-round in the exact word order used by the SPARC routine.
    x[b] ^= rol32((x[a] + x[d]) & MASK32, 7)
    x[e] ^= rol32((x[b] + x[a]) & MASK32, 9)
    x[d] ^= rol32((x[e] + x[b]) & MASK32, 13)
    x[a] ^= rol32((x[d] + x[e]) & MASK32, 18)

def salsa20_block_custom(key: bytes, sigma: bytes) -> bytes:
    if len(key) != 32:
        raise ValueError("key must be 32 bytes")
    if len(sigma) != 16:
        raise ValueError("sigma/custom constant must be 16 bytes")

    state = [0] * 16
    state[0] = int.from_bytes(sigma[0:4], "little")
    state[5] = int.from_bytes(sigma[4:8], "little")
    state[10] = int.from_bytes(sigma[8:12], "little")
    state[15] = int.from_bytes(sigma[12:16], "little")

    state[1:5] = list(struct.unpack("<4I", key[:16]))
    state[11:15] = list(struct.unpack("<4I", key[16:]))

    # The binary initializes both 32-bit words of these fields to zero.
    state[6] = 0
    state[7] = 0
    state[8] = 0
    state[9] = 0

    x = state.copy()

    # Ten double-rounds = Salsa20/20.
    for _ in range(10):
        # Column round
        for args in [
            (0, 4, 12, 8),
            (5, 9, 1, 13),
            (10, 14, 6, 2),
            (15, 3, 11, 7),
        ]:
            quarter_round(x, *args)

        # Row round
        for args in [
            (0, 1, 3, 2),
            (5, 6, 4, 7),
            (10, 11, 9, 8),
            (15, 12, 14, 13),
        ]:
            quarter_round(x, *args)

    output_words = [(x[i] + state[i]) & MASK32 for i in range(16)]
    return struct.pack("<16I", *output_words)

def validate_arguments(number: int, password: bytes, expected: bytes) -> bool:
    # 20234 = 0x4F0A; the binary alternates its high and low bytes.
    mask = bytes([(number >> 8) & 0xFF, number & 0xFF])
    transformed = bytes(ch ^ mask[i % 2] for i, ch in enumerate(password))
    return transformed == expected

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "elf",
        nargs="?",
        default=str(Path(__file__).resolve().parents[1] /
                    "artifacts/extracted/stage3/olala"),
        help="extracted SPARC ELF (default: packaged artifact)"
    )
    parser.add_argument("--number", type=int, default=NUMBER)
    parser.add_argument("--password", default=PASSWORD.decode("ascii"))
    args = parser.parse_args()

    blob = Path(args.elf).read_bytes()
    password = args.password.encode("ascii")
    expected = blob[CHECK_OFF:CHECK_OFF + 16]
    if not validate_arguments(args.number, password, expected):
        raise SystemExit("argument check failed")

    ciphertext = blob[CIPHERTEXT_OFF:CIPHERTEXT_OFF + CIPHERTEXT_LEN]
    keystream = salsa20_block_custom(KEY, password)
    plaintext = bytes(a ^ b for a, b in zip(ciphertext, keystream))

    print("number:", args.number, hex(args.number))
    print("password:", password.decode("ascii"))
    print("XOR validation bytes:", expected.hex())
    print("key:", KEY.decode("ascii"))
    print("custom sigma:", password.decode("ascii"))
    print("ciphertext:", ciphertext.hex())
    print("plaintext bytes:", plaintext.hex())
    print("plaintext:", plaintext.rstrip(b"\x00").decode("utf-8", errors="replace"))

if __name__ == "__main__":
    main()
