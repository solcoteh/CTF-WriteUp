#!/usr/bin/env python3
"""Minimal DEX 039 string/class/method metadata inspector (stdlib only).

This is not a full Dalvik disassembler. It extracts the DEX string table and
method/code-item offsets for the challenge's app classes, enough to locate the
MainActivity control flow for a follow-up inspection in JADX/smali.
"""
from __future__ import annotations
import argparse
import struct
from pathlib import Path


def uleb(data: bytes, pos: int) -> tuple[int, int]:
    value = shift = 0
    while True:
        byte = data[pos]
        pos += 1
        value |= (byte & 0x7F) << shift
        if byte < 0x80:
            return value, pos
        shift += 7


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("dex", type=Path)
    args = ap.parse_args()
    data = args.dex.read_bytes()
    if not data.startswith(b"dex\n"):
        raise SystemExit("Not a DEX file")

    def u32(off: int) -> int:
        return struct.unpack_from("<I", data, off)[0]

    string_count, string_off = u32(56), u32(60)
    type_count, type_off = u32(64), u32(68)
    method_count, method_off = u32(88), u32(92)
    class_count, class_off = u32(96), u32(100)

    strings: list[str] = []
    for i in range(string_count):
        off = u32(string_off + 4 * i)
        _, pos = uleb(data, off)  # UTF-16 length; byte sequence ends at NUL.
        end = data.index(0, pos)
        strings.append(data[pos:end].decode("utf-8", "replace"))

    types = [strings[u32(type_off + 4 * i)] for i in range(type_count)]
    methods: list[tuple[str, str]] = []
    for i in range(method_count):
        class_idx, proto_idx, name_idx = struct.unpack_from("<HHI", data, method_off + 8 * i)
        methods.append((types[class_idx], strings[name_idx]))

    print("DEX:", data[:8].decode("ascii", "replace"))
    print("String IDs:", string_count, "Method IDs:", method_count, "Class defs:", class_count)

    relevant_values = {
        "ctf = require('import')\nctf.check('%s')\n",
        "userdata",
        "boolean",
        "true",
        "false",
        "package",
        "loaders",
        ".lua",
        "/?.lua",
        "print",
        "Cannot override print",
    }
    print("\nRelevant string IDs:")
    for i, value in enumerate(strings):
        if value in relevant_values:
            print(f"  string@{i}: {value!r}")

    print("\nApp class methods (code offsets are DEX file offsets):")
    for i in range(class_count):
        class_idx, access, super_idx, interfaces, source, annotations, class_data_off, static_values = struct.unpack_from(
            "<8I", data, class_off + 32 * i
        )
        class_name = types[class_idx]
        if class_name not in {
            "Ls/bespalov/androlua/MainActivity;",
            "Ls/bespalov/androlua/MainActivity$1;",
            "Ls/bespalov/androlua/MainActivity$2;",
        }:
            continue
        print("\n", class_name)
        if not class_data_off:
            continue
        pos = class_data_off
        static_fields, pos = uleb(data, pos)
        instance_fields, pos = uleb(data, pos)
        direct_methods, pos = uleb(data, pos)
        virtual_methods, pos = uleb(data, pos)
        # Skip encoded fields (delta index, access flags).
        for count in (static_fields, instance_fields):
            idx = 0
            for _ in range(count):
                delta, pos = uleb(data, pos)
                _, pos = uleb(data, pos)
                idx += delta
        # Direct and virtual method lists use delta-encoded method indexes.
        for count in (direct_methods, virtual_methods):
            idx = 0
            for _ in range(count):
                delta, pos = uleb(data, pos)
                access_flags, pos = uleb(data, pos)
                code_off, pos = uleb(data, pos)
                idx += delta
                owner, name = methods[idx]
                if owner == class_name:
                    print(f"  {name:<30} access=0x{access_flags:x} code_off=0x{code_off:x}")


if __name__ == "__main__":
    main()
