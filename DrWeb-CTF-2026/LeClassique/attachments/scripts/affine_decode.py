#!/usr/bin/env python3
"""Reproduce the classical Affine-cipher decoding for LeClassique.

Alphabetic alphabet: A..Z (a=0 .. z=25)
Encryption: C = (11*P + 8) mod 26
Decryption: P = 19*(C - 8) mod 26 = (19*C + 4) mod 26
Digits: encryption C = (P - 2) mod 10; decryption P = (C + 2) mod 10
Non-alphanumeric characters are passed through unchanged.
"""
from __future__ import annotations

import string

A = 11
B = 8
A_INV = 19  # 11 * 19 = 209 = 1 (mod 26)

PASSWORD_CIPHERTEXT = "G3GS@LETB@41TA@1FUS@2J67@RJVV@4RLF@6KNK@"
FLAG_CIPHERTEXT_PARTS = ["PnQa@", "t080@", "2{3EC@", "5F2}@"]


def decrypt_char(ch: str) -> str:
    if ch in string.ascii_uppercase:
        x = ord(ch) - ord("A")
        return chr(ord("A") + ((A_INV * x + 4) % 26))
    if ch in string.ascii_lowercase:
        x = ord(ch) - ord("a")
        return chr(ord("a") + ((A_INV * x + 4) % 26))
    if ch in string.digits:
        return str((int(ch) + 2) % 10)
    return ch


def encrypt_char(ch: str) -> str:
    if ch in string.ascii_uppercase:
        x = ord(ch) - ord("A")
        return chr(ord("A") + ((A * x + B) % 26))
    if ch in string.ascii_lowercase:
        x = ord(ch) - ord("a")
        return chr(ord("a") + ((A * x + B) % 26))
    if ch in string.digits:
        return str((int(ch) - 2) % 10)
    return ch


def transform(text: str, fn) -> str:
    return "".join(fn(ch) for ch in text)


def main() -> None:
    print("[1] Affine parameters")
    print("    Encryption: C = (11*P + 8) mod 26")
    print("    Decryption: P = (19*C + 4) mod 26")
    print("    Digits:     P = (C + 2) mod 10")

    print("\n[2] Decode the password literal")
    decoded_password_with_groups = transform(PASSWORD_CIPHERTEXT, decrypt_char)
    decoded_password = decoded_password_with_groups.replace("@", "")
    print("    Encoded :", PASSWORD_CIPHERTEXT)
    print("    Decoded :", decoded_password_with_groups)
    print("    Input   :", decoded_password)
    assert transform(decoded_password_with_groups, encrypt_char) == PASSWORD_CIPHERTEXT

    print("\n[3] Decode each success-output fragment")
    decoded_parts = []
    for part in FLAG_CIPHERTEXT_PARTS:
        decoded = transform(part, decrypt_char)
        decoded_parts.append(decoded)
        print(f"    {part!r:10} -> {decoded!r}")

    flag = "".join(part.replace("@", "") for part in decoded_parts)
    print("\n[4] Reassembled flag")
    print("   ", flag)
    assert flag == "DrWeb2024{5CQ7V4}"

    # Round-trip checks make accidental changes to the constants obvious.
    for original, decoded in zip(FLAG_CIPHERTEXT_PARTS, decoded_parts):
        assert transform(decoded, encrypt_char) == original


if __name__ == "__main__":
    main()
