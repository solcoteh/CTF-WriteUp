#!/usr/bin/env python3
"""Recover the embedded flag from the BadWebble challenge's .enc file."""

import argparse
import re
from pathlib import Path
from struct import unpack_from


KEY = bytes.fromhex("e3 e4 de ad be ef de ad be ef de ad be ef a1 a2")
BLOCK_SIZE = 0xA000
FLAG_PATTERN = re.compile(rb"DrWeb[0-9]*\{[^{}\x00-\x20\x7f-\xff]{1,120}\}")


def decode(data):
    decoded = bytearray(len(data))
    for offset, byte in enumerate(data):
        slot = offset % len(KEY)
        key_byte = KEY[slot]
        if 6 <= slot <= 9:
            value = (byte + key_byte) & 0xFF
        elif 10 <= slot <= 13:
            value = (byte - key_byte) & 0xFF
        else:
            value = byte ^ key_byte
        decoded[offset] = ((value >> 3) | (value << 5)) & 0xFF
    return bytes(decoded)


def encode_window(decoded, start):
    encoded = bytearray()
    for offset, byte in enumerate(decoded, start):
        value = ((byte << 3) | (byte >> 5)) & 0xFF
        slot = offset % len(KEY)
        key_byte = KEY[slot]
        if 6 <= slot <= 9:
            encoded.append((value - key_byte) & 0xFF)
        elif 10 <= slot <= 13:
            encoded.append((value + key_byte) & 0xFF)
        else:
            encoded.append(value ^ key_byte)
    return bytes(encoded)


def find_literal_run(block, flag_start, flag_end):
    """Return the one-based frame number, command offset and literal word count."""
    frame_start = 0
    frame_number = 0
    while frame_start + 4 <= flag_start:
        frame_size = unpack_from("<I", block, frame_start)[0]
        position = frame_start + 4
        frame_end = position + frame_size
        if frame_size == 0 or frame_size % 4 or frame_end > len(block):
            return None
        frame_number += 1

        while position < frame_end:
            command = unpack_from("<I", block, position)[0]
            kind = command >> 24
            words = command & 0xFFFFFF
            payload = position + 4
            if kind == 1:
                next_position = payload + 4 * words
            elif kind == 2:
                next_position = payload + 4
            elif kind in (0, 3):
                next_position = payload
            else:
                return None
            if next_position > frame_end:
                return None
            if kind == 1 and payload <= flag_start < flag_end <= next_position:
                return frame_number, position, words
            position = next_position

        frame_start = frame_end
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("enc", type=Path, help="the BadWebble.enc file from the archive")
    args = parser.parse_args()
    try:
        encrypted = args.enc.read_bytes()
    except OSError as error:
        parser.exit(1, f"Could not read the input: {error}\n")

    if not encrypted or len(encrypted) % BLOCK_SIZE:
        parser.exit(1, "Expected nonempty BadWebble.enc in 40960-byte blocks.\n")

    decoded = decode(encrypted)
    matches = list(FLAG_PATTERN.finditer(decoded))
    if len(matches) != 1:
        parser.exit(1, f"Expected one flag-shaped string; found {len(matches)}.\n")

    match = matches[0]
    flag = match.group()
    start, end = match.span()
    if encode_window(flag, start) != encrypted[start:end]:
        parser.exit(1, "Re-encoding did not match the source bytes.\n")

    block_index, in_block = divmod(start, BLOCK_SIZE)
    block_start = block_index * BLOCK_SIZE
    block = decoded[block_start:block_start + BLOCK_SIZE]
    location = find_literal_run(block, in_block, in_block + len(flag))
    if location is None:
        parser.exit(1, "Could not verify the flag inside a literal frame record.\n")
    frame_number, command_offset, words = location

    print(f"Flag: {flag.decode('ascii')}")
    print(f"Offset: 0x{start:06X} ({start}) in BadWebble.enc")
    print(f"Block: {block_index + 1} (zero-based index {block_index})")
    print(f"Frame within block: {frame_number}")
    print(f"Literal record: 0x{block_start + command_offset:06X} ({words} words)")
    print(f"Re-encoding: {len(flag)} source bytes matched exactly")


if __name__ == "__main__":
    main()
