#!/usr/bin/env bash
set -euo pipefail

ARCHIVE="${1:-Pytuition.7z}"
OUT="${2:-extracted}"
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"

if ! command -v 7z >/dev/null 2>&1; then
  echo "[-] 7z command not found. Install p7zip/7zip first." >&2
  exit 1
fi

if [[ ! -f "$ARCHIVE" ]]; then
  echo "[-] Archive not found: $ARCHIVE" >&2
  exit 1
fi

mkdir -p "$OUT"
echo "[+] Listing archive contents..."
7z l -pdrweb "$ARCHIVE"

echo
echo "[+] Extracting archive..."
7z x -y -pdrweb "-o$OUT" "$ARCHIVE"

PART1="$OUT/part1.bin"
PART2="$OUT/part2.bin"

for target in "$PART1" "$PART2"; do
  if [[ ! -f "$target" ]]; then
    echo "[-] Expected extracted file not found: $target" >&2
    exit 1
  fi
done

echo
echo "[+] Static file inspection..."
"$SCRIPT_DIR/inspect.sh" "$PART1" "$PART2"

echo
echo "[+] Decoding and verifying constants..."
python3 "$SCRIPT_DIR/solve.py" --verify "$PART1" "$PART2"
