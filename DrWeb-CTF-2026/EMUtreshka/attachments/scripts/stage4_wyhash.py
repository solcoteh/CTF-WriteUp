#!/usr/bin/env python3
"""
Decrypt the seven 32-byte strings in the MIPS64 ELF using the custom wyhash64_x10.
"""
from pathlib import Path
import argparse
import struct

MASK64 = (1 << 64) - 1
C1 = 0x60BEE2BEE120FC15
C2 = 0xA3B195354A39B70D
C3 = 0x1B03738712FAD5C9

# selector: (first right-shift, encrypted-string block index)
SELECTORS = {
    0x1337: (0, 0),
    0xDEAD: (4, 1),
    0xBEEF: (8, 2),
    0xFACE: (12, 3),
    0xFEED: (16, 4),
    0xBABE: (20, 5),
    0xC0FF: (24, 6),
}
DATA_FILE_OFFSET = 0x10000
STRING_TABLE_OFFSET = 0x10
STRING_LEN = 32

def mul128(a: int, b: int):
    product = (a & MASK64) * (b & MASK64)
    return product & MASK64, (product >> 64) & MASK64

def wyhash64(value: int) -> int:
    x = (value + C1) & MASK64

    low, high = mul128(x, C2)
    mixed = low ^ (((high << 3) & MASK64) | (low >> 61))

    low2, high2 = mul128(mixed, C3)
    return (low2 ^ (((high2 << 1) & MASK64) | (low2 >> 63))) & MASK64

def wyhash64_x10(value: int) -> int:
    for _ in range(10):
        value = wyhash64(value)
    return value

def decrypt_variant(blob: bytes, input_value: int, selector: int) -> bytes:
    if selector not in SELECTORS:
        raise ValueError(f"unknown selector {selector:#x}")

    first_shift, block_index = SELECTORS[selector]
    hashes = [
        wyhash64_x10(input_value >> shift)
        for shift in range(first_shift, first_shift + 4)
    ]

    # The four 64-bit results are stored little-endian in memory.
    stream = b"".join(struct.pack("<Q", h) for h in hashes)

    encrypted_offset = (
        DATA_FILE_OFFSET + STRING_TABLE_OFFSET + block_index * STRING_LEN
    )
    encrypted = blob[encrypted_offset:encrypted_offset + STRING_LEN]
    if len(encrypted) != STRING_LEN:
        raise ValueError("ELF too short for selected encrypted string")

    return bytes(a ^ b for a, b in zip(encrypted, stream))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "elf",
        nargs="?",
        default=str(Path(__file__).resolve().parents[1] /
                    "artifacts/extracted/stage4/almost"),
        help="extracted MIPS64 ELF (default: packaged artifact)"
    )
    parser.add_argument("--value", type=int, default=91738264)
    parser.add_argument("--selector", type=lambda s: int(s, 0), default=0xFEED)
    parser.add_argument("--all", action="store_true", help="decode every selector")
    args = parser.parse_args()

    blob = Path(args.elf).read_bytes()
    if args.all:
        for selector in SELECTORS:
            plaintext = decrypt_variant(blob, args.value, selector)
            print(f"{selector:#06x}: {plaintext.rstrip(bytes([0])).decode('utf-8', errors='replace')}")
    else:
        plaintext = decrypt_variant(blob, args.value, args.selector)
        print("input value:", args.value)
        print("selector:", args.selector, hex(args.selector))
        print("plaintext bytes:", plaintext.hex())
        print("plaintext:", plaintext.rstrip(bytes([0])).decode("utf-8", errors="replace"))

if __name__ == "__main__":
    main()
