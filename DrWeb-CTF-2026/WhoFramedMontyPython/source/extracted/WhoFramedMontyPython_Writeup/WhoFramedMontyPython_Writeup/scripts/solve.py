#!/usr/bin/env python3
"""Recover the challenge flag by reversing the validator's integer transform."""
T = [
    144323128778537246264777,
    110659241038466537352599,
    201272379867681649699817,
    247624349675709870348059,
    245621479647718685476093,
]
R = [
    828385882606,
    1032849381450930,
    1405689420768219826,
    154991326850610,
    9576329706570,
]
BLOCK_SIZE = 8
MULTIPLIER = 29262
ADDEND = 17
XOR_KEY = 4529


def recover_one(target: int, remainder: int, index: int) -> bytes:
    # Each input chunk is eight ASCII bytes (the last one may end in 0x06 padding).
    # Its first byte is printable, so a >= int.from_bytes(b" " * 8, "big").
    min_a = int.from_bytes(b" " * BLOCK_SIZE, "big")
    min_modulus = ((min_a + ADDEND) * MULTIPLIER) ^ XOR_KEY
    max_quotient = target // min_modulus

    candidates = []
    difference = target - remainder
    for quotient in range(1, max_quotient + 1):
        if difference % quotient:
            continue
        modulus = difference // quotient
        multiplied = modulus ^ XOR_KEY
        if multiplied % MULTIPLIER:
            continue
        integer_value = multiplied // MULTIPLIER - ADDEND
        if not 0 <= integer_value < (1 << (8 * BLOCK_SIZE)):
            continue
        block = integer_value.to_bytes(BLOCK_SIZE, "big")
        if not all(32 <= byte <= 126 or byte == 6 for byte in block):
            continue
        if (((integer_value + ADDEND) * MULTIPLIER) ^ XOR_KEY) != modulus:
            continue
        if target % modulus != remainder:
            continue
        candidates.append((quotient, block))

    if len(candidates) != 1:
        raise ValueError(f"Expected one printable block for index {index}, got {candidates!r}")
    quotient, block = candidates[0]
    print(f"  block {index}: quotient={quotient}, bytes={block!r}")
    return block


def recover_blocks():
    return [recover_one(t, r, i) for i, (t, r) in enumerate(zip(T, R), 1)]


def remove_pkcs7_like_padding(data: bytes) -> bytes:
    pad = data[-1]
    if not 1 <= pad <= BLOCK_SIZE or data[-pad:] != bytes([pad]) * pad:
        raise ValueError("Invalid 0xNN padding")
    return data[:-pad]


def main():
    blocks = recover_blocks()
    raw = remove_pkcs7_like_padding(b"".join(blocks))
    flag = raw.decode("ascii")
    print("\nFlag:")
    print(flag)


if __name__ == "__main__":
    main()
