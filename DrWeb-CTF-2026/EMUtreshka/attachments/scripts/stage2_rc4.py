#!/usr/bin/env python3
"""
Recover the intended RC4 key from the PowerPC quiz ELF and decrypt its 64-byte blob.
All parsing is static; the target ELF is not executed.
"""
from pathlib import Path
import argparse
import struct

QUESTION_TABLE_OFF = 0x10048
OPTION_TABLE_OFF = 0x10078
ALPHABET_OFF = 0x10138
ANSWERS_OFF = 0x10168
REFERENCE_KEY_OFF = 0x10174
CIPHERTEXT_OFF = 0x1398
CIPHERTEXT_LEN = 64
RODATA_VA_BASE = 0x10000000

def read_c_string(blob: bytes, va: int) -> str:
    off = va - RODATA_VA_BASE
    if off < 0 or off >= len(blob):
        return f"<bad pointer {va:#x}>"
    end = blob.find(b"\x00", off)
    if end < 0:
        end = len(blob)
    return blob[off:end].decode("latin-1", errors="replace")

def rc4(key: bytes, data: bytes) -> bytes:
    if not key:
        raise ValueError("RC4 key cannot be empty")
    state = list(range(256))
    j = 0

    # Key Scheduling Algorithm (KSA)
    for i in range(256):
        j = (j + state[i] + key[i % len(key)]) & 0xFF
        state[i], state[j] = state[j], state[i]

    # Pseudo-Random Generation Algorithm (PRGA)
    i = 0
    j = 0
    out = bytearray()
    for byte in data:
        i = (i + 1) & 0xFF
        j = (j + state[i]) & 0xFF
        state[i], state[j] = state[j], state[i]
        k = state[(state[i] + state[j]) & 0xFF]
        out.append(byte ^ k)
    return bytes(out)

def recover(blob: bytes):
    questions = []
    for i in range(12):
        va = struct.unpack_from(">I", blob, QUESTION_TABLE_OFF + 4 * i)[0]
        questions.append(read_c_string(blob, va))

    options = []
    for i in range(48):
        va = struct.unpack_from(">I", blob, OPTION_TABLE_OFF + 4 * i)[0]
        options.append(read_c_string(blob, va))

    alphabet = blob[ALPHABET_OFF:ALPHABET_OFF + 48]
    answers = blob[ANSWERS_OFF:ANSWERS_OFF + 12]
    reference_key = blob[REFERENCE_KEY_OFF:REFERENCE_KEY_OFF + 12]

    if len(alphabet) != 48 or len(answers) != 12:
        raise ValueError("unexpected data layout")

    # answer values are 1-based original option indexes.
    key = bytes(alphabet[4 * q + (answer - 1)] for q, answer in enumerate(answers))

    ciphertext = blob[CIPHERTEXT_OFF:CIPHERTEXT_OFF + CIPHERTEXT_LEN]
    plaintext = rc4(key, ciphertext)
    return questions, options, answers, alphabet, key, reference_key, ciphertext, plaintext

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "elf",
        nargs="?",
        default=str(Path(__file__).resolve().parents[1] /
                    "artifacts/extracted/stage2/quiz"),
        help="extracted PowerPC ELF (default: packaged artifact)"
    )
    args = parser.parse_args()

    blob = Path(args.elf).read_bytes()
    questions, options, answers, alphabet, key, reference_key, ciphertext, plaintext = recover(blob)

    print("Questions and original option table:")
    for q, question in enumerate(questions):
        opts = options[4*q:4*q+4]
        print(f"{q+1:02d}. {question}")
        for i, option in enumerate(opts, 1):
            print(f"    {i}. {option}")
        print(f"    embedded answer index: {answers[q]}")

    print("\nAlphabet:", alphabet.decode("latin-1"))
    print("Answer vector:", list(answers))
    print("Derived RC4 key:", key.decode("latin-1"))
    print("Reference key in data:", reference_key.decode("latin-1"))
    print("Ciphertext:", ciphertext.hex())
    print("Plaintext:", repr(plaintext))
    print("Readable plaintext:", plaintext.rstrip(b"\x00").decode("utf-8", errors="replace"))

if __name__ == "__main__":
    main()
