#!/usr/bin/env python3
"""Extract the Russian hint stored as a DEX fill-array-data payload.

Usage:
    python scripts/extract_hidden_hint.py input/quiz.apk
"""
from __future__ import annotations

import argparse
import pathlib
import struct
import zipfile


def read_uleb128(data: bytes, offset: int) -> tuple[int, int]:
    value = 0
    shift = 0
    while True:
        byte = data[offset]
        offset += 1
        value |= (byte & 0x7F) << shift
        if byte < 0x80:
            return value, offset
        shift += 7
        if shift > 35:
            raise ValueError("Invalid ULEB128 value")


def dex_strings(data: bytes) -> list[str]:
    count, offset = struct.unpack_from("<II", data, 0x38)
    result = []
    for index in range(count):
        string_offset = struct.unpack_from("<I", data, offset + 4 * index)[0]
        _utf16_length, pos = read_uleb128(data, string_offset)
        end = data.index(b"\x00", pos)
        result.append(data[pos:end].decode("utf-8", "replace"))
    return result


def find_method_code_offset(data: bytes, strings: list[str], class_descriptor: str, method_name: str) -> int:
    # type_ids -> descriptors
    type_count, type_offset = struct.unpack_from("<II", data, 0x40)
    types = [strings[struct.unpack_from("<I", data, type_offset + 4 * i)[0]] for i in range(type_count)]

    # method_ids: class_idx, proto_idx, name_idx
    method_count, method_offset = struct.unpack_from("<II", data, 0x58)
    methods = []
    for i in range(method_count):
        class_idx, _proto_idx, name_idx = struct.unpack_from("<HHI", data, method_offset + 8 * i)
        methods.append((class_idx, strings[name_idx]))

    class_count, class_offset = struct.unpack_from("<II", data, 0x60)
    for i in range(class_count):
        class_idx, _access, _super, _interfaces, _source, _annotations, class_data_off, _static_values = struct.unpack_from(
            "<8I", data, class_offset + 32 * i
        )
        if types[class_idx] != class_descriptor or class_data_off == 0:
            continue

        pos = class_data_off
        static_count, pos = read_uleb128(data, pos)
        instance_count, pos = read_uleb128(data, pos)
        direct_count, pos = read_uleb128(data, pos)
        virtual_count, pos = read_uleb128(data, pos)

        for _ in range(static_count + instance_count):
            _diff, pos = read_uleb128(data, pos)
            _access, pos = read_uleb128(data, pos)

        for count in (direct_count, virtual_count):
            method_index = 0
            for _ in range(count):
                diff, pos = read_uleb128(data, pos)
                _access, pos = read_uleb128(data, pos)
                code_off, pos = read_uleb128(data, pos)
                method_index += diff
                owner_idx, name = methods[method_index]
                if owner_idx == class_idx and name == method_name:
                    if code_off == 0:
                        raise ValueError("Target method is native/abstract and has no code item")
                    return code_off
    raise ValueError(f"Could not find {class_descriptor}->{method_name}")


def extract_hint(apk_path: pathlib.Path) -> str:
    with zipfile.ZipFile(apk_path) as apk:
        dex = apk.read("classes2.dex")

    strings = dex_strings(dex)
    code_off = find_method_code_offset(
        dex, strings, "Lcom/example/myapplication/UnusedActivity;", "setStringText"
    )
    _registers, _ins, _outs, _tries, _debug, insns_size = struct.unpack_from("<HHHHII", dex, code_off)
    insns = struct.unpack_from("<" + "H" * insns_size, dex, code_off + 16)

    for index, word in enumerate(insns):
        if (word & 0xFF) != 0x26:  # fill-array-data
            continue
        relative = struct.unpack_from("<i", struct.pack("<HH", insns[index + 1], insns[index + 2]))[0]
        payload_index = index + relative
        if insns[payload_index] != 0x0300:
            continue
        element_width = insns[payload_index + 1]
        element_count = insns[payload_index + 2] | (insns[payload_index + 3] << 16)
        if element_width != 1:
            raise ValueError(f"Expected byte array payload, got element width {element_width}")
        payload_offset = code_off + 16 + (payload_index + 4) * 2
        raw = dex[payload_offset : payload_offset + element_count]
        return raw.decode("utf-8")
    raise ValueError("No byte-array payload found in target method")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("apk", type=pathlib.Path)
    parser.add_argument("-o", "--output", type=pathlib.Path)
    args = parser.parse_args()
    hint = extract_hint(args.apk)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(hint, encoding="utf-8")
    print(hint)


if __name__ == "__main__":
    main()
