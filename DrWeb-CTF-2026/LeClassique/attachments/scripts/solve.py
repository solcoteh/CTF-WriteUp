#!/usr/bin/env python3
"""End-to-end static solution for LeClassique.

Pipeline: APK -> assets/import.lua -> XXTEA -> custom Lua 5.3 chunk -> parse
-> sentinel/affine string decoding -> expected password and flag fragments.

The script asserts every intermediate result (hashes, proto/instruction counts,
upvalue bindings, decoded strings, affine round trips) and exits non-zero on
any mismatch.

Usage:
    python solve.py [app-release.apk]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import zipfile
from pathlib import Path

import luac53_custom as lua
import xxtea_decode as xxtea

CHALLENGE_DIR = Path(__file__).resolve().parents[2]
DEFAULT_APK = CHALLENGE_DIR / "source" / "unpacked" / "LeClassique_zip" / "app-release.apk"

EXPECTED_ASSET_SHA256 = "b4221b58b38527422bcfdedbad9340e49380e9f3428b61a2ce76340a55c2e0ef"
EXPECTED_PROTOS = 15
EXPECTED_INSTRUCTIONS = 403
EXPECTED_PASSWORD = "O5OIFCBX63BE3VUI4T89PTNN6PFV8MRM"
EXPECTED_FLAG = "DrWeb2024{5CQ7V4}"
EXPECTED_WRONG = "Wrong password"

# (raw dumped string, value after the native sentinel decode)
STRING_PAIRS = [
    ("G3GS@", "O5OI"),
    ("LETB@", "FCBX"),
    ("41TA@", "63BE"),
    ("1FUS@", "3VUI"),
    ("2J67@", "4T89"),
    ("RJVV@", "PTNN"),
    ("4RLF@", "6PFV"),
    ("6KNK@", "8MRM"),
    ("PnQa@", "DrWe"),
    ("t080@", "b202"),
    ("2{3EC@", "4{5CQ"),
    ("5F2}@", "7V4}"),
    ("Qngv@", "Wron"),
    ("w`ri@", "g pa"),
    ("yyqg@", "sswo"),
    ("np@", "rd"),
    ("yjnsvw@", "string"),
    ("Svfizsp`svruj:`abraejap`i`yjnsvw.@", "Invalid input: expected a string."),
]


def read_asset(apk: Path) -> bytes:
    with zipfile.ZipFile(apk) as archive:
        return archive.read(xxtea.ASSET_NAME)


def trace_closure_bindings(main: lua.Proto) -> dict[str, list[tuple[str, int] | None]]:
    """Resolve CLOSURE upvalues from the straight-line register setup in main.

    Only LOADK/MOVE/NEWTABLE/CLOSURE are tracked; the main chunk sets every
    register used by the two closures in straight-line code, and the final
    assertions below fail loudly if that assumption ever breaks.
    """
    registers: dict[int, tuple[str, int] | None] = {}
    bindings: dict[str, list[tuple[str, int] | None]] = {}
    for ins in main.code:
        op = ins & 0x3F
        a = (ins >> 6) & 0xFF
        b = (ins >> 23) & 0x1FF
        bx = (ins >> 14) & 0x3FFFF
        if op == 1:      # LOADK
            registers[a] = ("K", bx)
        elif op == 0:    # MOVE
            registers[a] = registers.get(b)
        elif op == 11:   # NEWTABLE
            registers[a] = ("table", 0)
        elif op == 44:   # CLOSURE
            proto = main.protos[bx]
            bindings[proto.index] = [
                registers.get(index) if instack else ("upvalue", index)
                for instack, index in proto.upvalues
            ]
            registers[a] = ("closure", bx)
        else:
            # Any other instruction may write R(A); stop trusting that register.
            registers.pop(a, None)
    return bindings


def constant_string(proto: lua.Proto, index: int) -> str:
    kind, value = proto.constants[index]
    assert kind == "str", f"K{index} of {proto.index} is {kind}, not str"
    return value


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("apk", nargs="?", type=Path, default=DEFAULT_APK)
    parser.add_argument("--json", type=Path, help="write an evidence summary here")
    args = parser.parse_args()

    asset = read_asset(args.apk)
    assert hashlib.sha256(asset).hexdigest() == EXPECTED_ASSET_SHA256
    chunk = xxtea.decode_asset(asset)
    assert hashlib.sha256(chunk).hexdigest() == xxtea.EXPECTED_CHUNK_SHA256

    root = lua.parse_chunk(chunk)
    protos = list(root.walk())
    instructions = sum(len(proto.code) for proto in protos)
    assert len(protos) == EXPECTED_PROTOS, len(protos)
    assert instructions == EXPECTED_INSTRUCTIONS, instructions

    # Every sentinel string is affine-decoded by the native LoadString and can
    # be re-encoded to the exact bytes stored in the chunk.
    decoded_constants = {value for proto in protos for kind, value in proto.constants if kind == "str"}
    for raw, decoded in STRING_PAIRS:
        assert decoded in decoded_constants, decoded
        assert lua.affine_encode(decoded) + "@" == raw, (raw, decoded)
        assert bytes([len(raw) + 1]) + raw.encode("latin-1") in chunk, raw

    bindings = trace_closure_bindings(root)
    check = bindings["main.12"]
    assert check[1] == ("closure", 11)
    assert check[2:10] == [("K", k) for k in (23, 24, 25, 26, 35, 36, 37, 38)]
    assert check[10:14] == [("K", k) for k in (27, 28, 29, 30)]
    assert check[14:18] == [("K", k) for k in (31, 32, 33, 34)]

    password = "".join(constant_string(root, k) for k in (23, 24, 25, 26, 35, 36, 37, 38))
    flag = "".join(constant_string(root, k) for k in (27, 28, 29, 30))
    wrong = "".join(constant_string(root, k) for k in (31, 32, 33, 34))
    assert password == EXPECTED_PASSWORD, password
    assert flag == EXPECTED_FLAG, flag
    assert wrong == EXPECTED_WRONG, wrong

    print(f"[+] asset SHA-256       {hashlib.sha256(asset).hexdigest()}")
    print(f"[+] bytecode SHA-256    {hashlib.sha256(chunk).hexdigest()}")
    print(f"[+] protos/instructions {len(protos)}/{instructions}")
    print(f"[+] expected password   {password}")
    print(f"[+] success fragments   {flag}")
    print(f"[+] failure fragments   {wrong}")
    print(f"[+] flag                {flag}")

    if args.json:
        evidence = {
            "asset_sha256": hashlib.sha256(asset).hexdigest(),
            "bytecode_sha256": hashlib.sha256(chunk).hexdigest(),
            "bytecode_bytes": len(chunk),
            "protos": len(protos),
            "instructions": instructions,
            "expected_password": password,
            "flag": flag,
            "wrong_password_message": wrong,
            "sentinel_strings": [{"raw": raw, "decoded": decoded} for raw, decoded in STRING_PAIRS],
            "opcode_names_source": "libluajava_x86.so luaP_opnames @ vaddr 0x4a600 (stock Lua 5.3.3 order)",
        }
        args.json.write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
        print(f"[+] wrote {args.json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
