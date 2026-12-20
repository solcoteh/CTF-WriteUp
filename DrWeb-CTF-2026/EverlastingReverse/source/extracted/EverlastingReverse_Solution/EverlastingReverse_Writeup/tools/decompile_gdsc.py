#!/usr/bin/env python3
"""Minimal Godot 4.3 / GDSC tokenizer-buffer reader and source pretty-printer.

The GDSC file stores identifiers, Variant constants, source-line maps and tokens.
It is not VM bytecode. This script reconstructs readable GDScript token text.
Comments and original whitespace are not present in the exported token stream.
"""
from __future__ import annotations
import argparse, json, struct, subprocess
from pathlib import Path

LEX = {
    4: "<", 5: "<=", 6: ">", 7: ">=", 8: "==", 9: "!=", 10: "and", 11: "or",
    12: "not", 13: "&&", 14: "||", 15: "!", 16: "&", 17: "|", 18: "~", 19: "^",
    20: "<<", 21: ">>", 22: "+", 23: "-", 24: "*", 25: "**", 26: "/", 27: "%",
    28: "=", 29: "+=", 30: "-=", 31: "*=", 32: "**=", 33: "/=", 34: "%=", 35: "<<=",
    36: ">>=", 37: "&=", 38: "|=", 39: "^=", 40: "if", 41: "elif", 42: "else",
    43: "for", 44: "while", 45: "break", 46: "continue", 47: "pass", 48: "return",
    49: "match", 50: "when", 51: "as", 52: "assert", 53: "await", 54: "breakpoint",
    55: "class", 56: "class_name", 57: "const", 58: "enum", 59: "extends", 60: "func",
    61: "in", 62: "is", 63: "namespace", 64: "preload", 65: "self", 66: "signal",
    67: "static", 68: "super", 69: "trait", 70: "var", 71: "void", 72: "yield",
    73: "[", 74: "]", 75: "{", 76: "}", 77: "(", 78: ")", 79: ",", 80: ";",
    81: ".", 82: "..", 83: ":", 84: "$", 85: "->", 86: "_", 90: "PI", 91: "TAU",
    92: "INF", 93: "NAN", 94: "<<<<<<<", 95: "`", 96: "?"
}


def decompress_zstd(payload: bytes) -> bytes:
    try:
        import zstandard as zstd  # type: ignore
        return zstd.ZstdDecompressor().decompress(payload)
    except ImportError:
        proc = subprocess.run(["zstd", "-d", "-q", "-c"], input=payload, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if proc.returncode:
            raise RuntimeError("Install zstandard (`pip install zstandard`) or the zstd CLI")
        return proc.stdout


def load_gdsc(path: Path) -> tuple[int, bytes]:
    raw = path.read_bytes()
    if raw[:4] != b"GDSC":
        raise ValueError(f"{path}: missing GDSC magic")
    version, uncompressed_size = struct.unpack_from("<II", raw, 4)
    if uncompressed_size:
        contents = decompress_zstd(raw[12:])
        if len(contents) != uncompressed_size:
            raise ValueError(f"{path}: decompressed size mismatch")
    else:
        contents = raw[12:]
    return version, contents


def parse_variant(buf: bytes, pos: int):
    header = struct.unpack_from("<I", buf, pos)[0]
    typ, flags = header & 0xFF, header >> 16
    pos += 4
    u32 = lambda p: struct.unpack_from("<I", buf, p)[0]
    if typ == 0: return None, pos
    if typ == 1:
        value = u32(pos) != 0; return value, pos + 4
    if typ == 2:
        if flags & 1: return struct.unpack_from("<q", buf, pos)[0], pos + 8
        return struct.unpack_from("<i", buf, pos)[0], pos + 4
    if typ == 3:
        if flags & 1: return struct.unpack_from("<d", buf, pos)[0], pos + 8
        return struct.unpack_from("<f", buf, pos)[0], pos + 4
    if typ in (4, 21):
        n = u32(pos); pos += 4
        value = buf[pos:pos+n].decode("utf-8", "replace")
        return value, pos + ((n + 3) // 4) * 4
    if typ == 22:  # NodePath
        name_count = u32(pos); sub_count = u32(pos + 4); flags2 = u32(pos + 8); pos += 12
        parts = []
        for _ in range(name_count + sub_count):
            n = u32(pos); pos += 4
            parts.append(buf[pos:pos+n].decode("utf-8", "replace"))
            pos += ((n + 3) // 4) * 4
        return ("NodePath", parts, flags2), pos
    if typ == 20:
        return ("Color", struct.unpack_from("<4f", buf, pos)), pos + 16
    if typ == 5:
        fmt = "<2d" if flags & 1 else "<2f"
        return ("Vector2", struct.unpack_from(fmt, buf, pos)), pos + struct.calcsize(fmt)
    if typ == 6:
        return ("Vector2i", struct.unpack_from("<2i", buf, pos)), pos + 8
    if typ == 9:
        fmt = "<3d" if flags & 1 else "<3f"
        return ("Vector3", struct.unpack_from(fmt, buf, pos)), pos + struct.calcsize(fmt)
    if typ == 10:
        return ("Vector3i", struct.unpack_from("<3i", buf, pos)), pos + 12
    if typ == 12:
        fmt = "<4d" if flags & 1 else "<4f"
        return ("Vector4", struct.unpack_from(fmt, buf, pos)), pos + struct.calcsize(fmt)
    if typ == 13:
        return ("Vector4i", struct.unpack_from("<4i", buf, pos)), pos + 16
    if typ == 27:
        count = u32(pos) & 0x7FFFFFFF; pos += 4; result = {}
        for _ in range(count):
            key, pos = parse_variant(buf, pos); value, pos = parse_variant(buf, pos); result[key] = value
        return result, pos
    if typ == 28:
        count = u32(pos) & 0x7FFFFFFF; pos += 4; result = []
        for _ in range(count):
            value, pos = parse_variant(buf, pos); result.append(value)
        return result, pos
    if typ == 29:
        count = u32(pos); pos += 4
        return ("PackedByteArray", buf[pos:pos+count]), pos + ((count + 3) // 4) * 4
    if typ == 30:
        count = u32(pos); pos += 4
        values = struct.unpack_from("<" + "i" * count, buf, pos)
        return ("PackedInt32Array", values), pos + ((count * 4 + 3) // 4) * 4
    if typ == 31:
        count = u32(pos); pos += 4
        values = struct.unpack_from("<" + "q" * count, buf, pos)
        return ("PackedInt64Array", values), pos + ((count * 8 + 3) // 4) * 4
    if typ == 32:
        count = u32(pos); pos += 4
        values = struct.unpack_from("<" + "f" * count, buf, pos)
        return ("PackedFloat32Array", values), pos + ((count * 4 + 3) // 4) * 4
    if typ == 33:
        count = u32(pos); pos += 4
        values = struct.unpack_from("<" + "d" * count, buf, pos)
        return ("PackedFloat64Array", values), pos + ((count * 8 + 3) // 4) * 4
    if typ == 34:
        count = u32(pos); pos += 4; values = []
        for _ in range(count):
            n = u32(pos); pos += 4
            values.append(buf[pos:pos+n].decode("utf-8", "replace"))
            pos += ((n + 3) // 4) * 4
        return values, pos
    raise ValueError(f"unsupported Variant type {typ} at offset 0x{pos-4:x}")


def parse_gdsc(path: Path):
    version, buf = load_gdsc(path)
    if version != 100:
        raise ValueError(f"{path}: expected Godot 4.3 tokenizer version 100, got {version}")
    id_count, const_count, line_count, _reserved, token_count = struct.unpack_from("<IIIII", buf, 0)
    pos = 20
    identifiers = []
    for _ in range(id_count):
        n = struct.unpack_from("<I", buf, pos)[0]; pos += 4
        raw = buf[pos:pos+n*4]; pos += n*4
        identifiers.append(bytes(x ^ 0xB6 for x in raw).decode("utf-32le"))
    constants = []
    for _ in range(const_count):
        value, pos = parse_variant(buf, pos); constants.append(value)
    columns = {}
    for _ in range(line_count):
        index, _line = struct.unpack_from("<II", buf, pos); pos += 8
        # line numbers are already carried by each token; the first map is consumed for layout parity.
    for _ in range(line_count):
        index, column = struct.unpack_from("<II", buf, pos); pos += 8
        columns[index] = column
    tokens = []
    for index in range(token_count):
        first = buf[pos]
        if first & 0x80:
            word, line = struct.unpack_from("<II", buf, pos); pos += 8
            typ, value_index = word & 0x7F, word >> 8
        else:
            typ = first; line = struct.unpack_from("<I", buf, pos + 1)[0]; pos += 5
            value_index = None
        if typ in (1, 2): value = identifiers[value_index]
        elif typ in (3, 97): value = constants[value_index]
        else: value = None
        tokens.append((index, typ, value, line))
    if pos != len(buf):
        raise ValueError(f"{path}: parser consumed {pos} of {len(buf)} bytes")
    return tokens, columns


def render_token(token) -> str:
    _index, typ, value, _line = token
    if typ in (1, 2): return str(value)
    if typ in (3, 97):
        if isinstance(value, str): return json.dumps(value, ensure_ascii=False)
        if value is True: return "true"
        if value is False: return "false"
        if value is None: return "null"
        if isinstance(value, float): return str(int(value)) if value.is_integer() else repr(value)
        return str(value)
    return LEX.get(typ, f"<TOKEN_{typ}>")


def render_line(tokens) -> str:
    out = ""; previous = None
    binary = {LEX[i] for i in range(4, 40)} | {"->"}
    for token in tokens:
        text = render_token(token)
        if not out:
            out = text; previous = text; continue
        need_space = True
        if text in {")", "]", "}", ",", ".", ";"}: need_space = False
        if previous in {"(", "[", ".", "$"}: need_space = False
        if text == "(": need_space = previous in {"if", "for", "while", "match", "assert", "await", "return"}
        if text == "[": need_space = False
        if text in binary or previous in binary: need_space = True
        if previous in {"not", "!", "~", "$"}: need_space = False
        if previous in {",", ":"}: need_space = True
        if need_space: out += " "
        out += text
        previous = text
    return out


def decompile(path: Path) -> Path:
    tokens, columns = parse_gdsc(path)
    grouped = []
    for token in tokens:
        if not grouped or grouped[-1][0] != token[3]:
            grouped.append((token[3], []))
        grouped[-1][1].append(token)
    lines = []
    for _line, group in grouped:
        indent = max(0, columns.get(group[0][0], 1) - 1)
        lines.append(" " * indent + render_line(group))
    output = path.with_suffix(".gd")
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return output


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("project_dir", type=Path, help="directory containing extracted .gdc files")
    args = ap.parse_args()
    files = sorted(args.project_dir.rglob("*.gdc"))
    if not files:
        raise SystemExit("no .gdc files found")
    for path in files:
        output = decompile(path)
        print(f"{path.relative_to(args.project_dir)} -> {output.name}")
    print(f"Decompiled {len(files)} scripts. Tokenized source does not preserve comments/original whitespace.")

if __name__ == "__main__":
    main()
