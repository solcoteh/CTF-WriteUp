#!/usr/bin/env python3
"""Reproduce the password transformation and C64 screen-code flag decoding."""
from __future__ import annotations
import argparse
from pathlib import Path

TARGET_DATA = bytes.fromhex("65 02 15 60 A7")
ENCODED_FLAG = bytes.fromhex(
    "73 2A 64 07 06 04 08 02 35 0B "
    "3C 0B 00 12 35 38 0E 25 11 09"
)
FLAG_LENGTH = 20


def invert_bit_range(buffer: list[int], start_bit: int, bit_count: int) -> None:
    """Toggle a contiguous bit range; bit 0 is the MSB of buffer[0]."""
    if start_bit < 0 or bit_count < 1 or start_bit + bit_count > 32:
        raise ValueError("Bit range is outside the 32-bit temporary buffer")
    for bit_position in range(start_bit, start_bit + bit_count):
        byte_index = bit_position // 8
        bit_in_byte_from_msb = bit_position % 8
        mask = 1 << (7 - bit_in_byte_from_msb)
        buffer[byte_index] ^= mask


def scramble_password(clear_data: bytes) -> bytes:
    """Faithful high-level translation of assembly routine at $414B."""
    if len(clear_data) != 5:
        raise ValueError("Password data must be exactly five bytes")
    temp = list(clear_data[:4])
    current_byte = clear_data[4]
    current_index = 4

    while True:
        start_bit = current_byte >> 4
        bit_count = (current_byte & 0x0F) + 1
        invert_bit_range(temp, start_bit, bit_count)

        current_index -= 1
        if current_index < 0:
            break

        previous = temp[current_index]
        temp[current_index] = current_byte
        current_byte = previous

    return bytes([current_byte] + temp)


def descramble_password(scrambled_data: bytes) -> bytes:
    """Faithful high-level translation of assembly routine at $41B8."""
    if len(scrambled_data) != 5:
        raise ValueError("Password data must be exactly five bytes")
    current_byte = scrambled_data[0]
    temp = list(scrambled_data[1:])
    current_index = -1

    while True:
        start_bit = current_byte >> 4
        bit_count = (current_byte & 0x0F) + 1
        invert_bit_range(temp, start_bit, bit_count)

        current_index += 1
        if current_index >= 4:
            break

        previous = temp[current_index]
        temp[current_index] = current_byte
        current_byte = previous

    return bytes(temp + [current_byte])


def c64_hex_nibble(char: str) -> int:
    """Map a typed hexadecimal character to the C64 input's nibble value."""
    if "0" <= char <= "9":
        return ord(char) - ord("0")
    if "A" <= char.upper() <= "F":
        return ord(char.upper()) - ord("A") + 10
    raise ValueError(f"Not a hexadecimal character: {char!r}")


def parse_password(password: str) -> bytes:
    if len(password) != 10:
        raise ValueError("The C64 prompt expects exactly 10 hexadecimal characters")
    nibbles = [c64_hex_nibble(ch) for ch in password]
    return bytes((nibbles[i] << 4) | nibbles[i + 1] for i in range(0, 10, 2))


def typed_password_to_screencodes(password: str) -> bytes:
    """Return the bytes stored in password_string by the keyboard scan table.

    Digits retain their screen codes ($30-$39); A-F are represented by the
    mixed-screen-code values $01-$06, as emitted by scancode_to_petscii.
    """
    result = bytearray()
    for char in password:
        if "0" <= char <= "9":
            result.append(ord(char))
        elif "A" <= char.upper() <= "F":
            result.append(ord(char.upper()) - ord("A") + 1)
        else:
            raise ValueError(f"Not a supported hexadecimal character: {char!r}")
    return bytes(result)


def decode_flag_bytes(password: str) -> bytes:
    key = typed_password_to_screencodes(password)
    return bytes(ENCODED_FLAG[i] ^ key[i % 10] for i in range(FLAG_LENGTH))


def screencode_mixed_to_text(data: bytes) -> str:
    """Translate the mixed C64 screen-code output used by this challenge."""
    chars: list[str] = []
    punctuation = {0x3C: "{", 0x3E: "}"}
    for value in data:
        if 0x01 <= value <= 0x1A:       # lower-case a-z in screencode_mixed
            chars.append(chr(ord("a") + value - 1))
        elif 0x41 <= value <= 0x5A:     # upper-case A-Z
            chars.append(chr(value))
        elif 0x30 <= value <= 0x39:     # digits
            chars.append(chr(value))
        elif value in punctuation:
            chars.append(punctuation[value])
        else:
            chars.append(f"\\x{value:02x}")
    return "".join(chars)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("password", nargs="?", default="783BD680A7", help="10-character hex input")
    args = parser.parse_args()

    raw = parse_password(args.password)
    descrambled = descramble_password(raw)
    check_ok = descrambled[1:] == TARGET_DATA[1:]  # assembly checks indexes 4,3,2,1 only
    flag_bytes = decode_flag_bytes(args.password)
    flag_text = screencode_mixed_to_text(flag_bytes)

    print(f"[+] Typed password:             {args.password.upper()}")
    print(f"[+] Parsed five bytes:          {raw.hex(' ').upper()}")
    print(f"[+] After descramble ($41B8):   {descrambled.hex(' ').upper()}")
    print(f"[+] Expected data ($2315):      {TARGET_DATA.hex(' ').upper()}")
    print(f"[+] check_password ($446B):     {'PASS' if check_ok else 'FAIL'}")
    print("    Note: assembly compares bytes [4], [3], [2], [1]; byte [0] is not compared.")
    print(f"[+] C64 password_string bytes:  {typed_password_to_screencodes(args.password).hex(' ').upper()}")
    print(f"[+] Decoded screen-code bytes:  {flag_bytes.hex(' ').upper()}")
    print(f"[+] Flag:                       {flag_text}")

    if not check_ok:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
