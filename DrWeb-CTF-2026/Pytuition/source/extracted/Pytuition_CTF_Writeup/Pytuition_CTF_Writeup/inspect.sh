#!/usr/bin/env bash
set -euo pipefail

if [[ "$#" -lt 1 ]]; then
  echo "Usage: $0 <binary1> [binary2 ...]" >&2
  exit 2
fi

for target in "$@"; do
  if [[ ! -f "$target" ]]; then
    echo "[-] File not found: $target" >&2
    continue
  fi

  echo
  echo "===== $target ====="
  ls -lh -- "$target"
  file -- "$target"
  sha256sum -- "$target"

  echo
  echo "--- Matching printable strings ---"
  strings -a -- "$target" | grep -Ein \
    'Nuitka|__main__|BtQcd4642|36k5Yv_1n6hYb5l2PS' || true
done
