#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
WORK="${1:-$ROOT/reproduction}"
mkdir -p "$WORK/raw" "$WORK/project"

if ! command -v 7z >/dev/null 2>&1; then
  echo "Install 7-Zip (7z CLI) first; it is used to open the password-protected RAR." >&2
  exit 1
fi

7z x "$ROOT/original/EverlastingReverse.rar" "-o$WORK/raw" -pdrweb -y >/dev/null
python3 "$ROOT/tools/unpack_nrv2e.py" "$WORK/raw/game.exe" "$WORK/unpacked.bin"

if command -v gcc >/dev/null 2>&1 && test -f /usr/include/openssl/aes.h; then
  gcc -O3 -Wno-deprecated-declarations "$ROOT/tools/scan_pck_key.c" -lcrypto -o "$WORK/scan_pck_key"
  "$WORK/scan_pck_key" "$WORK/unpacked.bin" "$WORK/raw/game.pck"
else
  echo "Skipping optional key scan (requires gcc + OpenSSL headers); using the recovered key in decrypt_pck.py."
fi

python3 "$ROOT/tools/decrypt_pck.py" "$WORK/raw/game.pck" "$WORK/project"
python3 "$ROOT/tools/decompile_gdsc.py" "$WORK/project"
python3 "$ROOT/tools/solve_flag.py"
