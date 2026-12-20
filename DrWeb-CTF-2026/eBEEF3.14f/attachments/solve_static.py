#!/usr/bin/env python3
"""Statically recover eBEEF3.14f's flag from flag_guard, without running it.

The loader patches the BPF ``.rodata`` map before loading the program.  The
patch code is visible in ``flag_guard``'s .text: three ``movabs`` immediates
are stored into the map value buffer at [rdi+0x12c8], [rdi+0x12d0] and
[rdi+0x12d8] (VA 0x1b302-0x1b334).  Those 24 bytes are the runtime ``c1``
table.  The remaining tables come from the embedded BPF object:

    .rodata + 0x40  24-byte decoy c1 (xgfgsfg)
    .rodata + 0x74  24 x int32 permutation (affawfaf)
    .rodata + 0xd4  24-byte c2 (bnhnf)

The BPF check is ``user[i] = c1[i] XOR c2[perm[i]]``; inverting it with the
static ``c1`` yields the flag.

Usage:
    python solve_static.py [flag_guard]
"""
from __future__ import annotations

import argparse
import hashlib
import struct
from pathlib import Path

CHALLENGE_DIR = Path(__file__).resolve().parents[1]
DEFAULT_BINARY = CHALLENGE_DIR / "source" / "unpacked" / "eBEEF3_14f_tar_gz" / "flag_guard"

EXPECTED_BINARY_SHA256 = "e5aaae0a79f66658dcd04481ab119aa607aed917b836b9889de0fd9d20e96cfe"
EXPECTED_FLAG = "DrWeb{3bPf_1s_y0ur_fr3n}"
EXPECTED_DECOY = "I tricked you,but where?"

def patch_pattern(c1: bytes) -> bytes:
    """The exact loader instruction sequence that installs c1 into the map."""
    return (
        b"\x48\xb8" + c1[0:8] + b"\x49\x89\xd5\x48\x89\xfd"
        b"\x48\xba" + c1[8:16] + b"\x48\x89\x87\xc8\x12\x00\x00"
        b"\x48\xb8" + c1[16:24] + b"\x48\x89\x97\xd0\x12\x00\x00"
        b"\x48\x89\x87\xd8\x12\x00\x00"
    )


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def find_bpf_object(binary: bytes) -> tuple[int, bytes]:
    """Return (file offset, bytes) of the embedded EM_BPF ELF object."""
    hits = []
    start = 0
    while True:
        offset = binary.find(b"\x7fELF", start)
        if offset == -1:
            break
        if offset + 20 <= len(binary) and struct.unpack_from("<H", binary, offset + 18)[0] == 247:
            hits.append(offset)
        start = offset + 1
    if len(hits) != 1:
        raise ValueError(f"expected exactly one embedded BPF ELF, found {hits}")
    offset = hits[0]
    return offset, binary[offset:]


def elf_sections(data: bytes) -> dict[str, tuple[int, int]]:
    """Minimal ELF64 section table: name -> (offset, size)."""
    assert data[:4] == b"\x7fELF" and data[4] == 2
    shoff = struct.unpack_from("<Q", data, 0x28)[0]
    shentsize = struct.unpack_from("<H", data, 0x3A)[0]
    shnum = struct.unpack_from("<H", data, 0x3C)[0]
    shstrndx = struct.unpack_from("<H", data, 0x3E)[0]
    headers = []
    for index in range(shnum):
        base = shoff + index * shentsize
        name, _, _, _, offset, size, _, _, _, _ = struct.unpack_from("<IIQQQQIIQQ", data, base)
        headers.append((name, offset, size))
    name_table = headers[shstrndx][1]
    sections = {}
    for name, offset, size in headers:
        end = data.index(b"\0", name_table + name)
        sections[data[name_table + name:end].decode()] = (offset, size)
    return sections


def extract_tables(binary: bytes) -> dict[str, bytes]:
    """Pull c1 from the loader patch code and c2/perm/decoy from the BPF .rodata."""
    # The three immediates are unknown, so search for the fixed instruction
    # skeleton by matching the bytes around each immediate.
    qwords = []
    position = 0
    prefix = b"\x48\xb8"
    while True:
        offset = binary.find(prefix, position)
        if offset == -1:
            break
        qword = binary[offset + 2:offset + 10]
        if (binary[offset + 10:offset + 16] == b"\x49\x89\xd5\x48\x89\xfd"
                and binary[offset + 16:offset + 18] == b"\x48\xba"):
            qwords.append((offset, qword))
        position = offset + 1
    if len(qwords) != 1:
        raise ValueError(f"could not uniquely locate the map-patch sequence: {qwords}")
    patch_offset, first = qwords[0]
    second = binary[patch_offset + 18:patch_offset + 26]
    third = binary[patch_offset + 35:patch_offset + 43]
    pattern = patch_pattern(first + second + third)
    if binary[patch_offset:patch_offset + len(pattern)] != pattern:
        raise ValueError("map-patch instruction sequence does not match the expected template")
    c1 = first + second + third

    bpf_offset, bpf = find_bpf_object(binary)
    sections = elf_sections(bpf)
    ro_offset, ro_size = sections[".rodata"]
    rodata = bpf[ro_offset:ro_offset + ro_size]
    decoy = rodata[0x40:0x58]
    perm = struct.unpack_from("<24i", rodata, 0x74)
    c2 = rodata[0xD4:0xEC]
    if sorted(perm) != list(range(24)):
        raise ValueError("the .rodata permutation is not a permutation of 0..23")
    return {
        "c1": c1,
        "c2": c2,
        "perm": bytes(struct.pack("<24i", *perm)),
        "perm_values": perm,
        "decoy": decoy,
        "bpf_offset": bpf_offset,
        "patch_offset": patch_offset,
        "rodata": rodata,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("binary", nargs="?", type=Path, default=DEFAULT_BINARY)
    parser.add_argument("--json", type=Path, help="write an evidence summary here")
    args = parser.parse_args()

    binary = args.binary.read_bytes()
    assert sha256(binary) == EXPECTED_BINARY_SHA256, sha256(binary)
    tables = extract_tables(binary)
    c1, c2, perm = tables["c1"], tables["c2"], tables["perm_values"]

    decoy = bytes(tables["decoy"][i] ^ c2[perm[i]] for i in range(24)).decode("latin-1")
    flag = bytes(c1[i] ^ c2[perm[i]] for i in range(24)).decode("latin-1")
    assert decoy == EXPECTED_DECOY, decoy
    assert flag == EXPECTED_FLAG, flag

    print(f"[+] flag_guard SHA-256      {sha256(binary)}")
    print(f"[+] embedded BPF offset     {tables['bpf_offset']:#x}")
    print(f"[+] map-patch code offset   {tables['patch_offset']:#x}")
    print(f"[+] static c1 (loader)      {c1.hex()}")
    print(f"[+] c2 (.rodata)            {c2.hex()}")
    print(f"[+] permutation            {perm}")
    print(f"[+] decoy plaintext         {decoy!r}")
    print(f"[+] flag                    {flag}")

    if args.json:
        import json
        summary = {
            "flag_guard_sha256": sha256(binary),
            "embedded_bpf_offset": tables["bpf_offset"],
            "loader_map_patch_offset": tables["patch_offset"],
            "c1_from_loader": c1.hex(),
            "c2_from_bpf_rodata": c2.hex(),
            "perm_from_bpf_rodata": perm,
            "decoy_plaintext": decoy,
            "flag": flag,
        }
        args.json.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
        print(f"[+] wrote {args.json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
