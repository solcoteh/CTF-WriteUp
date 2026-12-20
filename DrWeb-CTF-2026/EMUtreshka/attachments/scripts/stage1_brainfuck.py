#!/usr/bin/env python3
"""
Decode the ten XOR-obfuscated Brainfuck programs embedded in emutreshka.
No target ELF is executed.
"""
from pathlib import Path
import argparse

DATA_FILE_OFFSET = 0x10000
PROGRAMS_OFFSET = 0x10
BLOCK_SIZE = 0x400
PROGRAM_COUNT = 10
XOR_KEY = 0x7A
TAPE_SIZE = 30000

def build_bracket_map(src: bytes):
    stack = []
    jumps = {}
    for i, op in enumerate(src):
        if op == ord("["):
            stack.append(i)
        elif op == ord("]"):
            if not stack:
                raise ValueError(f"unmatched ] at byte {i}")
            j = stack.pop()
            jumps[i] = j
            jumps[j] = i
    if stack:
        raise ValueError(f"unmatched [ at byte {stack[-1]}")
    return jumps

def run_brainfuck(src: bytes, max_steps: int = 20_000_000):
    jumps = build_bracket_map(src)
    tape = bytearray(TAPE_SIZE)
    ptr = 0
    pc = 0
    steps = 0
    out = bytearray()

    while pc < len(src):
        steps += 1
        if steps > max_steps:
            raise RuntimeError("Brainfuck step limit exceeded")
        op = src[pc]

        if op == ord(">"):
            ptr += 1
            if ptr >= TAPE_SIZE:
                raise RuntimeError("tape pointer moved past end")
        elif op == ord("<"):
            ptr -= 1
            if ptr < 0:
                raise RuntimeError("tape pointer moved before start")
        elif op == ord("+"):
            tape[ptr] = (tape[ptr] + 1) & 0xFF
        elif op == ord("-"):
            tape[ptr] = (tape[ptr] - 1) & 0xFF
        elif op == ord("."):
            out.append(tape[ptr])
        elif op == ord(","):
            # These challenge programs do not require stdin.
            tape[ptr] = 0
        elif op == ord("[") and tape[ptr] == 0:
            pc = jumps[pc]
        elif op == ord("]") and tape[ptr] != 0:
            pc = jumps[pc]

        pc += 1

    return bytes(out), steps

def decode_programs(elf: bytes):
    programs = []
    for index in range(PROGRAM_COUNT):
        start = DATA_FILE_OFFSET + PROGRAMS_OFFSET + index * BLOCK_SIZE
        block = elf[start:start + BLOCK_SIZE]
        if len(block) != BLOCK_SIZE:
            raise ValueError(f"ELF too short for program {index + 1}")
        encrypted = block.split(b"\x00", 1)[0]
        decoded = bytes(byte ^ XOR_KEY for byte in encrypted)
        output, steps = run_brainfuck(decoded)
        programs.append((decoded, output, steps))
    return programs

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "elf",
        nargs="?",
        default=str(Path(__file__).resolve().parents[1] /
                    "artifacts/extracted/stage1/emutreshka"),
        help="extracted AArch64 ELF (default: packaged artifact)"
    )
    parser.add_argument("--dump-dir", help="optional directory to write decoded .bf files")
    args = parser.parse_args()

    blob = Path(args.elf).read_bytes()
    programs = decode_programs(blob)

    dump_dir = Path(args.dump_dir) if args.dump_dir else None
    if dump_dir:
        dump_dir.mkdir(parents=True, exist_ok=True)

    for i, (src, output, steps) in enumerate(programs, 1):
        if dump_dir:
            (dump_dir / f"bf{i}.bf").write_bytes(src)
        print(f"[{i:02d}] decoded_length={len(src)} steps={steps}")
        print(output.decode("utf-8", errors="replace"))

if __name__ == "__main__":
    main()
