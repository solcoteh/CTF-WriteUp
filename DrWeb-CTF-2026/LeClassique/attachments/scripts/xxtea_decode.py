#!/usr/bin/env python3
"""Decrypt LeClassique's ``assets/import.lua`` (XXTEA with a 17-byte trailer).

Asset format, as observed in the APK and reproduced from the native loader:

    body  || 16-byte key || 0xBB

``body`` is a whole number of 32-bit little-endian words.  The native XXTEA
implementation performs arithmetic (signed) right shifts in its MX function,
so this decoder reproduces that quirk instead of using the more common
unsigned-shift variant.  The decrypted buffer is ``chunk || uint32(len(chunk))``.

Usage:
    python xxtea_decode.py app-release.apk -o import.decrypted.lua
    python xxtea_decode.py raw/import.lua.bin -o import.decrypted.lua
"""
from __future__ import annotations

import argparse
import hashlib
import struct
import sys
import zipfile
from pathlib import Path

DELTA = 0x9E3779B9
TRAILER_MARKER = 0xBB
ASSET_NAME = "assets/import.lua"
EXPECTED_CHUNK_SHA256 = "86a60cb5f78427e157644162eeadce4b917b9faf227d4f333b716af4ac979be6"
EXPECTED_CHUNK_BYTES = 3279


def _s32(value: int) -> int:
    """Interpret ``value`` as a signed 32-bit integer."""
    value &= 0xFFFFFFFF
    return value - 0x100000000 if value & 0x80000000 else value


def _mx(total: int, y: int, z: int, key: list[int], index: int) -> int:
    """XXTEA MX step with the native build's signed right shifts."""
    z_shr5 = _s32(z) >> 5
    y_shr3 = _s32(y) >> 3
    y_shl2 = (y << 2) & 0xFFFFFFFF
    z_shl4 = (z << 4) & 0xFFFFFFFF
    left = ((z_shr5 & 0xFFFFFFFF) ^ y_shl2) + ((y_shr3 & 0xFFFFFFFF) ^ z_shl4)
    right = ((total ^ y) & 0xFFFFFFFF) + ((key[index] ^ z) & 0xFFFFFFFF)
    return (left & 0xFFFFFFFF) ^ (right & 0xFFFFFFFF)


def xxtea_decrypt(data: bytes, key: bytes) -> bytes:
    """Decrypt ``data`` (a multiple of 4 bytes) with a 16-byte XXTEA key."""
    if len(data) % 4:
        raise ValueError("XXTEA input length must be a multiple of 4")
    if len(key) != 16:
        raise ValueError("XXTEA key must be 16 bytes")
    words = list(struct.unpack(f"<{len(data) // 4}I", data))
    k = list(struct.unpack("<4I", key))
    n = len(words)
    rounds = 6 + 52 // n
    total = (rounds * DELTA) & 0xFFFFFFFF
    y = words[0]
    while total:
        e = (total >> 2) & 3
        for p in range(n - 1, 0, -1):
            z = words[p - 1]
            words[p] = (words[p] - _mx(total, y, z, k, (p & 3) ^ e)) & 0xFFFFFFFF
            y = words[p]
        z = words[n - 1]
        words[0] = (words[0] - _mx(total, y, z, k, e)) & 0xFFFFFFFF
        y = words[0]
        total = (total - DELTA) & 0xFFFFFFFF
    return struct.pack(f"<{n}I", *words)


def decode_asset(raw: bytes) -> bytes:
    """Split the asset trailer, decrypt the body, and return the Lua chunk."""
    if len(raw) < 18 or raw[-1] != TRAILER_MARKER:
        raise ValueError("asset does not end with the 0xBB trailer marker")
    body, key = raw[:-17], raw[-17:-1]
    if len(body) % 4:
        raise ValueError("asset body is not a multiple of 4 bytes")
    plain = xxtea_decrypt(body, key)
    length = struct.unpack_from("<I", plain, len(plain) - 4)[0]
    if not 4 * (len(plain) // 4) - 7 <= length <= 4 * (len(plain) // 4) - 4:
        raise ValueError(f"implausible embedded chunk length {length} for {len(plain)} decrypted bytes")
    chunk = plain[:length]
    if not chunk.startswith(b"\x1bLua"):
        raise ValueError("decrypted chunk does not start with the Lua signature")
    return chunk


def load_asset(path: Path) -> bytes:
    """Read the asset from the APK or from a raw ``import.lua`` file."""
    if path.suffix.lower() == ".apk" or zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as archive:
            return archive.read(ASSET_NAME)
    return path.read_bytes()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("asset", type=Path, help="APK containing assets/import.lua, or the raw asset")
    parser.add_argument("-o", "--output", type=Path, help="write the decrypted chunk here")
    args = parser.parse_args()

    chunk = decode_asset(load_asset(args.asset))
    digest = hashlib.sha256(chunk).hexdigest()
    print(f"[+] decrypted chunk: {len(chunk)} bytes, SHA-256 {digest}")
    if digest != EXPECTED_CHUNK_SHA256:
        print("[-] chunk hash does not match the analysed asset", file=sys.stderr)
        return 1
    if args.output:
        args.output.write_bytes(chunk)
        print(f"[+] wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
