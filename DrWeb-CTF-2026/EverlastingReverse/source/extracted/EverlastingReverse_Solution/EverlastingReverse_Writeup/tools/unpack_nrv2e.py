#!/usr/bin/env python3
"""Unpack the challenge's NRV2E/LE32 packed PE image.

This is a small, purpose-built decoder for the stub in EverlastingReverse/game.exe.
The source stream starts at file offset 0x21D and is decoded to the image area at RVA
0x1000. The first 0x1000 bytes of destination history are the mapped PE headers
(0x200 bytes) followed by zero-fill.
"""
from __future__ import annotations
import argparse
from pathlib import Path

SOURCE_OFFSET = 0x21D
PE_HEADERS_SIZE = 0x200
DEST_RVA = 0x1000

class BitReaderLE32:
    def __init__(self, data: bytes):
        self.data = data
        self.pos = 0
        self.word = 0
        self.bits_left = 0

    def bit(self) -> int:
        if self.bits_left:
            self.bits_left -= 1
            return (self.word >> self.bits_left) & 1
        if self.pos + 4 > len(self.data):
            raise EOFError(f"bitstream exhausted at input offset 0x{self.pos:x}")
        self.word = int.from_bytes(self.data[self.pos:self.pos + 4], "little")
        self.pos += 4
        self.bits_left = 31
        return (self.word >> 31) & 1


def nrv2e_decompress_le32(src: bytes, prefix: bytes, max_output: int = 100_000_000) -> tuple[bytes, int]:
    """Decode UCL NRV2E with a little-endian 32-bit bit buffer.

    `prefix` represents already-mapped memory immediately before the output area.
    It matters because the first back-reference in this particular stub reaches into
    the zero-filled gap before RVA 0x1000.
    """
    br = BitReaderLE32(src)
    out = bytearray(prefix)
    output_start = len(prefix)
    last_offset = 1

    while True:
        # Literal run.
        while br.bit():
            if br.pos >= len(src):
                raise EOFError("literal byte outside input")
            out.append(src[br.pos])
            br.pos += 1
            if len(out) - output_start > max_output:
                raise ValueError("maximum output size exceeded")

        # Match offset.
        offset = 1
        while True:
            offset = offset * 2 + br.bit()
            if br.bit():
                break
            offset = (offset - 1) * 2 + br.bit()

        if offset == 2:
            offset = last_offset
            length = br.bit()
        else:
            if br.pos >= len(src):
                raise EOFError("match offset byte outside input")
            offset = (offset - 3) * 256 + src[br.pos]
            br.pos += 1
            if offset == 0xFFFFFFFF:
                return bytes(out[output_start:]), br.pos
            length = (offset ^ 0xFFFFFFFF) & 1
            offset >>= 1
            offset += 1
            last_offset = offset

        if length:
            length = 1 + br.bit()
        elif br.bit():
            length = 3 + br.bit()
        else:
            length += 1
            while True:
                length = length * 2 + br.bit()
                if br.bit():
                    break
            length += 3

        length += int(offset > 0x500)
        if offset <= 0 or offset > len(out):
            raise ValueError(f"invalid look-behind distance {offset} at output size {len(out) - output_start}")

        # NRV copies overlap, so copy byte-by-byte.
        for _ in range(length + 1):
            out.append(out[-offset])

        if len(out) - output_start > max_output:
            raise ValueError("maximum output size exceeded")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("game_exe", type=Path, help="packed game.exe")
    ap.add_argument("output", type=Path, help="output raw memory-image segment")
    args = ap.parse_args()

    exe = args.game_exe.read_bytes()
    if exe[:2] != b"MZ":
        raise SystemExit("input does not look like a PE/MZ executable")
    if len(exe) <= SOURCE_OFFSET:
        raise SystemExit("input is shorter than the expected NRV2E stream offset")

    # The loader maps SizeOfHeaders=0x200 bytes and zero-fills through RVA 0xFFF.
    prefix = exe[:PE_HEADERS_SIZE] + b"\x00" * (DEST_RVA - PE_HEADERS_SIZE)
    unpacked, consumed = nrv2e_decompress_le32(exe[SOURCE_OFFSET:], prefix)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(unpacked)
    print(f"source offset : 0x{SOURCE_OFFSET:x}")
    print(f"bytes consumed: {consumed:,}")
    print(f"output bytes  : {len(unpacked):,}")
    print(f"output sha256 : {__import__('hashlib').sha256(unpacked).hexdigest()}")

if __name__ == "__main__":
    main()
