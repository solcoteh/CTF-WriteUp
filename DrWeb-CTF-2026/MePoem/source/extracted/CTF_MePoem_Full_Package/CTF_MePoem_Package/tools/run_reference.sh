#!/usr/bin/env bash
set -euo pipefail

# Requires the reference Shakespeare Programming Language toolchain:
# spl2c, spl.h, and libspl.a / libspl.so.
# Set SPL_INCLUDE and SPL_LIB if they are not in the compiler's default paths.

if ! command -v spl2c >/dev/null 2>&1; then
  echo "[-] spl2c not found. Install/build the SPL reference translator first." >&2
  echo "    See: https://krayon.github.io/shakespearelang/docs/shakespeare.html" >&2
  exit 1
fi

SPL_FILE="${SPL_FILE:-source/script.txt}"
SPL_INCLUDE="${SPL_INCLUDE:-.}"
SPL_LIB="${SPL_LIB:-.}"

spl2c < "$SPL_FILE" > script.c
gcc script.c -I "$SPL_INCLUDE" -L "$SPL_LIB" -lspl -lm -o script
./script | tee actual_output.txt
