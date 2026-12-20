#!/usr/bin/env python3
"""Readable equivalent of the obfuscated validator reconstructed from bytecode."""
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


def blocks(s: str, length: int):
    pad = (length - len(s) % length) % length
    s += chr(pad) * pad
    for i in range(0, len(s), length):
        yield s[i:i + length]


def validate(flag: str) -> bool:
    if not flag:
        return False
    candidate_blocks = list(blocks(flag, 8))
    if len(candidate_blocks) != len(T):
        return False
    for block, target, remainder in zip(candidate_blocks, T, R):
        value = int.from_bytes(block.encode(), "big")
        modulus = ((value + 17) * 29262) ^ 4529
        if target % modulus != remainder:
            return False
    return True


if __name__ == "__main__":
    candidate = input("Flag: ").strip()
    print("Correct!" if validate(candidate) else "Wrong flag.")
