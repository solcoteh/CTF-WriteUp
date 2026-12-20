#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
ARCHIVE="${1:-$ROOT/input/SmallMac.zip}"
OUT="${2:-$ROOT/recreated_extraction}"

python3 "$ROOT/extract_winzip_aes.py" "$ARCHIVE" -o "$OUT"
BIN="$OUT/CTF.app/Contents/MacOS/CTF"

file "$BIN"
strings -a -n 4 "$BIN" > "$OUT/strings.txt"
llvm-objdump --macho --syms "$BIN" > "$OUT/symbols.txt"
llvm-objdump --macho --disassemble --section=__text "$BIN" > "$OUT/disassembly.txt"
if command -v plutil >/dev/null 2>&1; then
  plutil -p "$OUT/CTF.app/Contents/Info.plist" > "$OUT/Info.plist.txt"
fi
printf '\nAnalysis artifacts written under: %s\n' "$OUT"
