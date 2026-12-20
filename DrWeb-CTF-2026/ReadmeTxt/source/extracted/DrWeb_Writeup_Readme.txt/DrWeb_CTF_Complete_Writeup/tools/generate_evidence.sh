#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
EXE="$ROOT/artifacts/encrypted/Crypt.exe"
EV="$ROOT/evidence"
mkdir -p "$EV"

command -v file >/dev/null
command -v objdump >/dev/null
command -v strings >/dev/null

file "$EXE" "$ROOT/artifacts/encrypted/pQo1eyYCrZfv0ndQhPPDSBqLStF39GKaO2RzHPVa-QWkW0==.encrypted" "$ROOT/artifacts/derived/DrWeb_recovered.pdf" > "$EV/file_identification.log"
objdump -h "$EXE" > "$EV/pe_sections.log"
objdump -p "$EXE" > "$EV/pe_headers_and_imports.log"
strings -a -n 4 "$EXE" > "$EV/pe_strings_ascii.log"
objdump -d -Mintel --start-address=0x4053e0 --stop-address=0x40551a "$EXE" > "$EV/disasm_keygen.asm"
objdump -d -Mintel --start-address=0x405520 --stop-address=0x405815 "$EXE" > "$EV/disasm_filename_transform.asm"
objdump -d -Mintel --start-address=0x40c140 --stop-address=0x40c250 "$EXE" > "$EV/disasm_x25519.asm"
objdump -d -Mintel --start-address=0x40c250 --stop-address=0x40c520 "$EXE" > "$EV/disasm_salsa20_8.asm"
objdump -d -Mintel --start-address=0x40c520 --stop-address=0x40c640 "$EXE" > "$EV/disasm_sha512.asm"
objdump -d -Mintel --start-address=0x40ce50 --stop-address=0x40d120 "$EXE" > "$EV/disasm_md5.asm"
objdump -d -Mintel --start-address=0x4121c6 --stop-address=0x412220 "$EXE" > "$EV/disasm_msvc_rand.asm"
objdump -d -Mintel --start-address=0x412d9c --stop-address=0x412e20 "$EXE" > "$EV/disasm_time_wrapper.asm"

echo "[OK] Evidence written to $EV"
