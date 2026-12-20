#!/usr/bin/env python3
"""Print reproducible metadata for the LeClassique APK."""
from __future__ import annotations
import argparse
import hashlib
import zipfile
from pathlib import Path

TARGETS = [
    "AndroidManifest.xml",
    "classes.dex",
    "assets/import.lua",
    "lib/armeabi-v7a/libluajava.so",
    "lib/x86/libluajava.so",
]


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def binary_xml_strings(data: bytes) -> list[str]:
    """Decode the first Android binary-XML string pool (sufficient for manifest IDs)."""
    if len(data) < 36 or data[0:2] != b"\x03\x00":
        return []
    # The string-pool chunk normally starts immediately after the 8-byte XML header.
    off = 8
    if data[off : off + 2] != b"\x01\x00":
        return []
    _, header_size, chunk_size = __import__("struct").unpack_from("<HHI", data, off)
    string_count, style_count, flags, strings_start, styles_start = __import__("struct").unpack_from("<IIIII", data, off + 8)
    offsets = __import__("struct").unpack_from("<" + "I" * string_count, data, off + header_size)
    base = off + strings_start
    utf8 = bool(flags & 0x100)
    result = []
    for rel in offsets:
        pos = base + rel
        if utf8:
            # UTF-8 pool stores UTF-16 length, then byte length, then bytes.
            def read_len(p: int) -> tuple[int, int]:
                x = data[p]
                p += 1
                if x & 0x80:
                    x = ((x & 0x7f) << 8) | data[p]
                    p += 1
                return x, p
            _, pos = read_len(pos)
            nbytes, pos = read_len(pos)
            result.append(data[pos : pos + nbytes].decode("utf-8", "replace"))
        else:
            n = __import__("struct").unpack_from("<H", data, pos)[0]
            pos += 2
            if n & 0x8000:
                n = ((n & 0x7fff) << 16) | __import__("struct").unpack_from("<H", data, pos)[0]
                pos += 2
            result.append(data[pos : pos + n * 2].decode("utf-16le", "replace"))
    return result


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("apk", type=Path)
    args = ap.parse_args()
    with zipfile.ZipFile(args.apk) as zf:
        names = set(zf.namelist())
        print("APK:", args.apk)
        print("Entries:", len(names))
        for name in TARGETS:
            if name not in names:
                print(f"MISSING  {name}")
                continue
            data = zf.read(name)
            print(f"{len(data):>10} bytes  {sha256(data)}  {name}")
        manifest = zf.read("AndroidManifest.xml")
        dex = zf.read("classes.dex")
        asset = zf.read("assets/import.lua")
        print("\nStatic indicators:")
        manifest_strings = binary_xml_strings(manifest)
        resources = zf.read("resources.arsc") if "resources.arsc" in names else b""
        print("  package identifier in manifest:", "s.bespalov.androlua" in manifest_strings)
        print("  main activity in manifest:", "s.bespalov.androlua.MainActivity" in manifest_strings)
        print("  app label in resources:", b"Crack Me DrWeb2024" in resources)
        print("  Lua 5.3.3 marker in x86 bridge:", b"Lua 5.3.3" in zf.read("lib/x86/libluajava.so"))
        print("  MainActivity Lua stub in DEX:", b"ctf = require('import')" in dex)
        print("  import.lua size:", len(asset))
        print("  import.lua starts with Lua bytecode signature:", asset.startswith(b"\x1bLua"))

if __name__ == "__main__":
    main()
