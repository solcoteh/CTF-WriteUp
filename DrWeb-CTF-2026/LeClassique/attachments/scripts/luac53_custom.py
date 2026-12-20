#!/usr/bin/env python3
"""Parse and disassemble LeClassique's customised Lua 5.3 bytecode.

The chunk is Lua 5.3.3 bytecode produced by a modified ``luac``/``libluajava``
whose only structural changes are:

* ``LoadString`` decodes short strings (content length <= 40) that end with an
  ``@`` sentinel.  The sentinel is stripped and the remaining characters are
  passed through the native affine decoder (see ``native_strings.py``).
  Longer strings are stored verbatim.
* The header is the ordinary 5.3 header (33 bytes), followed by the usual
  ``nupvalues`` byte of ``luaU_undump``.

Everything else follows stock Lua 5.3.3 ``lundump.c``: proto fields in the
order source, line range, params, vararg, stack, code, constants, upvalues,
protos, debug info.  The opcode order is the stock 5.3.3 order; it was read
back from the native ``luaP_opnames`` table at virtual address 0x4A600 of
``libluajava_x86.so``.

Usage:
    python luac53_custom.py import.decrypted.lua [--proto main.12] [--raw]
"""
from __future__ import annotations

import argparse
import struct
import sys
from dataclasses import dataclass, field
from pathlib import Path

LUA_SIGNATURE = b"\x1bLua"
LUAC_DATA = b"\x19\x93\r\n\x1a\n"
LUAI_MAXSHORTLEN = 40
SENTINEL = "@"

OPNAMES = [
    "MOVE", "LOADK", "LOADKX", "LOADBOOL", "LOADNIL", "GETUPVAL", "GETTABUP",
    "GETTABLE", "SETTABUP", "SETUPVAL", "SETTABLE", "NEWTABLE", "SELF", "ADD",
    "SUB", "MUL", "MOD", "POW", "DIV", "IDIV", "BAND", "BOR", "BXOR", "SHL",
    "SHR", "UNM", "BNOT", "NOT", "LEN", "CONCAT", "JMP", "EQ", "LT", "LE",
    "TEST", "TESTSET", "CALL", "TAILCALL", "RETURN", "FORLOOP", "FORPREP",
    "TFORCALL", "TFORLOOP", "SETLIST", "CLOSURE", "VARARG", "EXTRAARG",
]

# Arithmetic opcodes with the RK(B) op RK(C) shape (ADD..SHR, UNM/BNOT handled below).
BINARY_OPS = set(range(13, 25))
UNARY_OPS = {"UNM": 25, "BNOT": 26, "NOT": 27, "LEN": 28}
COMPARISON_OPS = {31: "EQ", 32: "LT", 33: "LE"}


def affine_decode(text: str) -> str:
    """Inverse of the challenge's affine transform, as implemented natively.

    Letters:  P = (19 * C + 4) mod 26, preserving case.
    Digits:   P = (C + 2) mod 10.
    Backtick: becomes a space.  Every other byte is unchanged.
    """
    out = []
    for ch in text:
        if "A" <= ch <= "Z":
            out.append(chr((ord(ch) - ord("A") - 8) * 19 % 26 + ord("A")))
        elif "a" <= ch <= "z":
            out.append(chr((ord(ch) - ord("a") - 8) * 19 % 26 + ord("a")))
        elif "0" <= ch <= "9":
            out.append(chr((int(ch) + 2) % 10 + ord("0")))
        elif ch == "`":
            out.append(" ")
        else:
            out.append(ch)
    return "".join(out)


def affine_encode(text: str) -> str:
    """Forward transform (C = (11P + 8) mod 26; digits C = (P - 2) mod 10)."""
    out = []
    for ch in text:
        if "A" <= ch <= "Z":
            out.append(chr((11 * (ord(ch) - ord("A")) + 8) % 26 + ord("A")))
        elif "a" <= ch <= "z":
            out.append(chr((11 * (ord(ch) - ord("a")) + 8) % 26 + ord("a")))
        elif "0" <= ch <= "9":
            out.append(chr((int(ch) - 2) % 10 + ord("0")))
        elif ch == " ":
            out.append("`")
        else:
            out.append(ch)
    return "".join(out)


def runtime_string(value: str | None) -> str | None:
    """Apply the native ``LoadString`` sentinel rule to a raw dumped string."""
    if value is None:
        return None
    if len(value) <= LUAI_MAXSHORTLEN and value.endswith(SENTINEL):
        return affine_decode(value[:-1])
    return value


@dataclass
class Proto:
    source: str | None = None
    linedefined: int = 0
    lastlinedefined: int = 0
    numparams: int = 0
    is_vararg: int = 0
    maxstacksize: int = 0
    code: list[int] = field(default_factory=list)
    constants: list[tuple[str, object]] = field(default_factory=list)
    upvalues: list[tuple[int, int]] = field(default_factory=list)
    protos: list["Proto"] = field(default_factory=list)
    lineinfo: list[int] = field(default_factory=list)
    locvars: list[tuple[str | None, int, int]] = field(default_factory=list)
    upvalue_names: list[str | None] = field(default_factory=list)
    index: str = "main"

    def walk(self):
        yield self
        for child in self.protos:
            yield from child.walk()


class Reader:
    def __init__(self, data: bytes, pos: int = 0):
        self.data = data
        self.pos = pos

    def byte(self) -> int:
        value = self.data[self.pos]
        self.pos += 1
        return value

    def take(self, count: int) -> bytes:
        chunk = self.data[self.pos:self.pos + count]
        if len(chunk) != count:
            raise ValueError("truncated chunk")
        self.pos += count
        return chunk

    def uint(self, count: int) -> int:
        return int.from_bytes(self.take(count), "little")

    def int32(self) -> int:
        return struct.unpack("<i", self.take(4))[0]

    def integer(self, count: int) -> int:
        return int.from_bytes(self.take(count), "little", signed=True)

    def number(self, count: int) -> float:
        return struct.unpack("<d" if count == 8 else "<f", self.take(count))[0]


class ChunkReader:
    def __init__(self, data: bytes):
        self.r = Reader(data)
        self.sizes: list[int] = []

    def header(self) -> None:
        r = self.r
        if r.take(4) != LUA_SIGNATURE:
            raise ValueError("not a Lua chunk")
        if r.byte() != 0x53:
            raise ValueError("unexpected Lua version")
        if r.byte() != 0:
            raise ValueError("unexpected Lua format")
        if r.take(6) != LUAC_DATA:
            raise ValueError("corrupted Lua header")
        self.sizes = [r.byte() for _ in range(5)]
        r.integer(self.sizes[3])  # LUAC_INT endianness probe
        r.number(self.sizes[4])   # LUAC_NUM float probe
        r.byte()                  # nupvalues of the main closure

    def string(self) -> str | None:
        r = self.r
        size = r.byte()
        if size == 0xFF:
            size = r.uint(self.sizes[1])
        if size == 0:
            return None
        raw = r.take(size - 1)
        if size - 1 <= LUAI_MAXSHORTLEN and raw.endswith(b"@"):
            return affine_decode(raw[:-1].decode("latin-1"))
        return raw.decode("latin-1")

    def proto(self, index: str = "main") -> Proto:
        r = self.r
        f = Proto(index=index)
        f.source = self.string()
        f.linedefined = r.int32()
        f.lastlinedefined = r.int32()
        f.numparams = r.byte()
        f.is_vararg = r.byte()
        f.maxstacksize = r.byte()
        f.code = [r.uint(self.sizes[2]) for _ in range(r.int32())]
        f.constants = []
        for _ in range(r.int32()):
            tag = r.byte()
            if tag == 0:
                f.constants.append(("nil", None))
            elif tag == 1:
                f.constants.append(("bool", r.byte()))
            elif tag == 3:
                f.constants.append(("float", r.number(self.sizes[4])))
            elif tag == 19:
                f.constants.append(("int", r.integer(self.sizes[3])))
            elif tag in (4, 20):
                f.constants.append(("str", self.string()))
            else:
                raise ValueError(f"unknown constant tag {tag} at {r.pos:#x}")
        f.upvalues = [(r.byte(), r.byte()) for _ in range(r.int32())]
        f.protos = [self.proto(f"{index}.{i}") for i in range(r.int32())]
        f.lineinfo = [r.int32() for _ in range(r.int32())]
        f.locvars = []
        for _ in range(r.int32()):
            name = self.string()
            f.locvars.append((name, r.int32(), r.int32()))
        f.upvalue_names = [self.string() for _ in range(r.int32())]
        return f


def parse_chunk(data: bytes) -> Proto:
    reader = ChunkReader(data)
    reader.header()
    proto = reader.proto()
    if reader.r.pos != len(data):
        raise ValueError(f"parsed {reader.r.pos} of {len(data)} bytes")
    return proto


def constant_repr(proto: Proto, index: int) -> str:
    if index >= len(proto.constants):
        return f"?K{index}"
    kind, value = proto.constants[index]
    return repr(value) if kind == "str" else str(value)


def rk(proto: Proto, operand: int) -> str:
    if operand < 256:
        return f"R{operand}"
    return f"K{operand - 256}({constant_repr(proto, operand - 256)})"


def disassemble(proto: Proto, pc: int, raw: int) -> str:
    op = raw & 0x3F
    a = (raw >> 6) & 0xFF
    c = (raw >> 14) & 0x1FF
    b = (raw >> 23) & 0x1FF
    bx = (raw >> 14) & 0x3FFFF
    sbx = bx - 131071
    ax = (raw >> 6) & 0x3FFFFFF
    name = OPNAMES[op] if op < len(OPNAMES) else f"OP{op}"

    if name == "MOVE":
        text = f"R{a} := R{b}"
    elif name == "LOADK":
        text = f"R{a} := K{bx} ({constant_repr(proto, bx)})"
    elif name == "LOADKX":
        text = f"R{a} := K<next EXTRAARG>"
    elif name == "LOADBOOL":
        text = f"R{a} := {bool(b)}; skip={c}"
    elif name == "LOADNIL":
        text = f"R{a}..R{a + b} := nil"
    elif name == "GETUPVAL":
        text = f"R{a} := U{b}"
    elif name == "GETTABUP":
        text = f"R{a} := U{b}[{rk(proto, c)}]"
    elif name == "GETTABLE":
        text = f"R{a} := R{b}[{rk(proto, c)}]"
    elif name == "SETTABUP":
        text = f"U{a}[{rk(proto, b)}] := {rk(proto, c)}"
    elif name == "SETUPVAL":
        text = f"U{a} := R{b}"
    elif name == "SETTABLE":
        text = f"R{a}[{rk(proto, b)}] := {rk(proto, c)}"
    elif name == "NEWTABLE":
        text = f"R{a} := {{}} (B={b}, C={c})"
    elif name == "SELF":
        text = f"R{a + 1} := R{b}; R{a} := R{b}[{rk(proto, c)}]"
    elif op in BINARY_OPS:
        text = f"R{a} := {rk(proto, b)} {name} {rk(proto, c)}"
    elif name in UNARY_OPS:
        text = f"R{a} := {name} R{b}"
    elif name == "CONCAT":
        text = f"R{a} := R{b}..R{c}"
    elif name == "JMP":
        text = f"pc {sbx:+d} -> {pc + 1 + sbx} (A={a})"
    elif op in COMPARISON_OPS:
        text = f"if ({rk(proto, b)} {name} {rk(proto, c)}) ~= {bool(a)} then pc++"
    elif name == "TEST":
        text = f"if not (R{a} <=> {bool(c)}) then pc++"
    elif name == "TESTSET":
        text = f"if (R{b} <=> {bool(c)}) then R{a} := R{b} else pc++"
    elif name == "CALL":
        text = f"R{a}..R{a + c - 2} := R{a}(R{a + 1}..R{a + b - 1}) (B={b}, C={c})"
    elif name == "TAILCALL":
        text = f"return R{a}(R{a + 1}..R{a + b - 1}) (C={c})"
    elif name == "RETURN":
        text = f"return R{a}..R{a + b - 2} (B={b})"
    elif name == "FORLOOP":
        text = f"R{a} += R{a + 2}; if R{a} <= R{a + 1} then pc {sbx:+d} -> {pc + 1 + sbx}"
    elif name == "FORPREP":
        text = f"R{a} -= R{a + 2}; pc {sbx:+d} -> {pc + 1 + sbx}"
    elif name == "TFORCALL":
        text = f"R{a + 3}..R{a + 2 + c} := R{a}(R{a + 1}, R{a + 2})"
    elif name == "TFORLOOP":
        text = f"if R{a + 1} ~= nil then R{a} := R{a + 1}; pc {sbx:+d} -> {pc + 1 + sbx}"
    elif name == "SETLIST":
        text = f"R{a}[...] := R{a + 1}.. (B={b}, C={c})"
    elif name == "CLOSURE":
        text = f"R{a} := closure(proto#{bx})"
    elif name == "VARARG":
        text = f"R{a}..R{a + b - 2} := ... (B={b})"
    elif name == "EXTRAARG":
        text = f"Ax={ax}"
    else:
        text = f"raw=0x{raw:08x}"
    return f"{name:10} {text}"


def dump_proto(proto: Proto, out) -> None:
    print(f"===== Proto {proto.index} lines={proto.linedefined}-{proto.lastlinedefined} "
          f"params={proto.numparams} vararg={proto.is_vararg} maxstack={proto.maxstacksize} "
          f"code={len(proto.code)} k={len(proto.constants)} up={len(proto.upvalues)} "
          f"sub={len(proto.protos)}", file=out)
    print(f"  source={proto.source!r} upvalues={proto.upvalues} "
          f"upvalue_names={proto.upvalue_names} locvars={proto.locvars}", file=out)
    for i, (kind, value) in enumerate(proto.constants):
        print(f"  K{i}: {kind} {value!r}", file=out)
    for pc, raw in enumerate(proto.code):
        print(f"  {pc:3d} [{pc + 1:04x}] {raw:08x} {disassemble(proto, pc, raw)}", file=out)
    for child in proto.protos:
        dump_proto(child, out)


def find(proto: Proto, index: str) -> Proto | None:
    for candidate in proto.walk():
        if candidate.index == index:
            return candidate
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("chunk", type=Path)
    parser.add_argument("--proto", help="only dump this proto, e.g. main.12")
    args = parser.parse_args()

    root = parse_chunk(args.chunk.read_bytes())
    target = find(root, args.proto) if args.proto else root
    if target is None:
        parser.error(f"proto {args.proto!r} not found")
    dump_proto(target, sys.stdout)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
