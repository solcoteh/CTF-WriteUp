#!/usr/bin/env python3
"""Final ChaCha20 decryption for EverlastingReverse (standard-library only)."""
from __future__ import annotations

CIPHERTEXT_HEX = "87c4bfe9734d256763a652158db975914b9be5421d5ae069e58a5ceb4cabccbda8"
KEY = b"base_cool_spider_thinking_screen"  # 32 ASCII bytes
NONCE = b"Black_spider"                   # 12 ASCII bytes
INITIAL_COUNTER = 1
ROUNDS = 20
MASK32 = 0xFFFFFFFF


def rotl32(x: int, n: int) -> int:
    return ((x << n) & MASK32) | (x >> (32 - n))


def quarter_round(x: list[int], a: int, b: int, c: int, d: int) -> None:
    x[a] = (x[a] + x[b]) & MASK32
    x[d] ^= x[a]; x[d] = rotl32(x[d], 16)
    x[c] = (x[c] + x[d]) & MASK32
    x[b] ^= x[c]; x[b] = rotl32(x[b], 12)
    x[a] = (x[a] + x[b]) & MASK32
    x[d] ^= x[a]; x[d] = rotl32(x[d], 8)
    x[c] = (x[c] + x[d]) & MASK32
    x[b] ^= x[c]; x[b] = rotl32(x[b], 7)


def chacha20_block(key: bytes, nonce: bytes, counter: int, rounds: int = 20) -> bytes:
    if len(key) != 32 or len(nonce) != 12:
        raise ValueError("IETF ChaCha20 needs a 32-byte key and a 12-byte nonce")
    if rounds not in (8, 12, 20):
        raise ValueError("rounds must be 8, 12 or 20")
    constants = b"expand 32-byte k"
    initial = [int.from_bytes(constants[i:i + 4], "little") for i in range(0, 16, 4)]
    initial += [int.from_bytes(key[i:i + 4], "little") for i in range(0, 32, 4)]
    initial += [counter & MASK32]
    initial += [int.from_bytes(nonce[i:i + 4], "little") for i in range(0, 12, 4)]
    work = initial.copy()
    for _ in range(rounds // 2):
        # Column round.
        quarter_round(work, 0, 4, 8, 12)
        quarter_round(work, 1, 5, 9, 13)
        quarter_round(work, 2, 6, 10, 14)
        quarter_round(work, 3, 7, 11, 15)
        # Diagonal round.
        quarter_round(work, 0, 5, 10, 15)
        quarter_round(work, 1, 6, 11, 12)
        quarter_round(work, 2, 7, 8, 13)
        quarter_round(work, 3, 4, 9, 14)
    return b"".join(((work[i] + initial[i]) & MASK32).to_bytes(4, "little") for i in range(16))


def chacha20_xor(data: bytes, key: bytes, nonce: bytes, counter: int = 1, rounds: int = 20) -> bytes:
    out = bytearray(len(data))
    for block_start in range(0, len(data), 64):
        stream = chacha20_block(key, nonce, counter, rounds)
        chunk = data[block_start:block_start + 64]
        for i, value in enumerate(chunk):
            out[block_start + i] = value ^ stream[i]
        counter = (counter + 1) & MASK32
    return bytes(out)


def main() -> None:
    ciphertext = bytes.fromhex(CIPHERTEXT_HEX)
    plaintext = chacha20_xor(ciphertext, KEY, NONCE, INITIAL_COUNTER, ROUNDS)
    print(plaintext.decode("ascii"))

if __name__ == "__main__":
    main()
