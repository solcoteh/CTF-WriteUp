#!/usr/bin/env python3
"""Static PE32+ triage using only the Python standard library."""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import struct
from pathlib import Path


def u16(data: bytes, off: int) -> int:
    return struct.unpack_from("<H", data, off)[0]


def u32(data: bytes, off: int) -> int:
    return struct.unpack_from("<I", data, off)[0]


def u64(data: bytes, off: int) -> int:
    return struct.unpack_from("<Q", data, off)[0]


def parse_pe(path: Path) -> dict:
    data = path.read_bytes()
    if data[:2] != b"MZ":
        raise ValueError("Not an MZ/PE file: missing DOS signature")
    pe_off = u32(data, 0x3C)
    if data[pe_off:pe_off + 4] != b"PE\0\0":
        raise ValueError("Missing PE signature")

    coff = pe_off + 4
    machine, section_count, timestamp, _, _, opt_size, characteristics = (
        struct.unpack_from("<HHIIIHH", data, coff)
    )
    opt = coff + 20
    magic = u16(data, opt)
    if magic != 0x20B:
        raise ValueError(f"This script expects PE32+ (0x20B), got {magic:#x}")

    entry_rva = u32(data, opt + 16)
    image_base = u64(data, opt + 24)
    section_alignment = u32(data, opt + 32)
    file_alignment = u32(data, opt + 36)
    size_image = u32(data, opt + 56)
    size_headers = u32(data, opt + 60)
    subsystem = u16(data, opt + 68)
    dll_characteristics = u16(data, opt + 70)
    directory_count = u32(data, opt + 108)

    directories = []
    for i in range(min(directory_count, 16)):
        directories.append(struct.unpack_from("<II", data, opt + 112 + i * 8))

    section_table = opt + opt_size
    sections = []
    for i in range(section_count):
        off = section_table + i * 40
        name = data[off:off + 8].split(b"\0", 1)[0].decode("ascii", "replace")
        virtual_size, rva, raw_size, raw_offset = struct.unpack_from(
            "<IIII", data, off + 8
        )
        section_flags = u32(data, off + 36)
        sections.append({
            "name": name,
            "virtual_size": virtual_size,
            "rva": rva,
            "raw_size": raw_size,
            "raw_offset": raw_offset,
            "flags": section_flags,
        })

    def rva_to_offset(rva: int) -> int:
        for section in sections:
            span = max(section["virtual_size"], section["raw_size"])
            if section["rva"] <= rva < section["rva"] + span:
                return section["raw_offset"] + rva - section["rva"]
        if rva < size_headers:
            return rva
        raise ValueError(f"RVA {rva:#x} is not mapped by a section")

    def c_string(offset: int) -> str:
        end = data.find(b"\0", offset)
        if end == -1:
            end = len(data)
        return data[offset:end].decode("ascii", "replace")

    imports = []
    if len(directories) > 1 and directories[1][0]:
        import_rva, _ = directories[1]
        import_offset = rva_to_offset(import_rva)
        for i in range(512):
            descriptor = struct.unpack_from("<IIIII", data, import_offset + i * 20)
            original_thunk, _, _, name_rva, first_thunk = descriptor
            if not any(descriptor):
                break
            dll_name = c_string(rva_to_offset(name_rva))
            thunk_rva = original_thunk or first_thunk
            thunk_offset = rva_to_offset(thunk_rva)
            names = []
            for j in range(4096):
                value = u64(data, thunk_offset + j * 8)
                if value == 0:
                    break
                if value & (1 << 63):
                    names.append(f"Ordinal_{value & 0xFFFF}")
                else:
                    name_offset = rva_to_offset(value & 0x7FFFFFFF)
                    names.append(c_string(name_offset + 2))  # skip 2-byte hint
            imports.append((dll_name, names))

    return {
        "data": data,
        "machine": machine,
        "section_count": section_count,
        "timestamp": timestamp,
        "characteristics": characteristics,
        "entry_rva": entry_rva,
        "image_base": image_base,
        "section_alignment": section_alignment,
        "file_alignment": file_alignment,
        "size_image": size_image,
        "size_headers": size_headers,
        "subsystem": subsystem,
        "dll_characteristics": dll_characteristics,
        "sections": sections,
        "imports": imports,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sample", type=Path, help="Path to the PE sample")
    args = parser.parse_args()

    info = parse_pe(args.sample)
    data = info["data"]
    timestamp = dt.datetime.fromtimestamp(
        info["timestamp"], tz=dt.timezone.utc
    ).isoformat()

    print(f"File: {args.sample}")
    print(f"Size: {len(data):,} bytes")
    print(f"MD5:    {hashlib.md5(data).hexdigest()}")
    print(f"SHA1:   {hashlib.sha1(data).hexdigest()}")
    print(f"SHA256: {hashlib.sha256(data).hexdigest()}")
    print(f"Machine: 0x{info['machine']:04x} (0x8664 = AMD64)")
    print(f"PE sections: {info['section_count']}")
    print(f"Timestamp (UTC): {timestamp}")
    print(f"ImageBase: 0x{info['image_base']:016x}")
    print(f"EntryPoint RVA: 0x{info['entry_rva']:08x}")
    print(f"EntryPoint VA:  0x{info['image_base'] + info['entry_rva']:016x}")
    print(f"SectionAlignment: 0x{info['section_alignment']:x}")
    print(f"FileAlignment: 0x{info['file_alignment']:x}")
    print(f"SizeOfImage: 0x{info['size_image']:x}")
    print(f"SizeOfHeaders: 0x{info['size_headers']:x}")
    print(f"Subsystem: {info['subsystem']} (3 = Windows CUI)")
    print(f"DLL characteristics: 0x{info['dll_characteristics']:04x}")
    print("\nSections:")
    for s in info["sections"]:
        print(
            f"  {s['name']:<8} RVA=0x{s['rva']:08x} "
            f"VirtualSize=0x{s['virtual_size']:x} "
            f"RawOffset=0x{s['raw_offset']:08x} "
            f"RawSize=0x{s['raw_size']:x} "
            f"Flags=0x{s['flags']:08x}"
        )

    print(f"\nImported DLLs: {len(info['imports'])}")
    for dll, names in info["imports"]:
        print(f"\n[{dll}] ({len(names)} imports)")
        for name in names:
            print(f"  {name}")


if __name__ == "__main__":
    main()
