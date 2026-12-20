#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
mkdir -p work

# Re-extract the RAR container and verify all three CRC32 values.
python3 tools/extract_rar3.py artifacts/Readme.txt.rar \
  --password drweb \
  --out work/reextracted \
  --keep-intermediate

# Reproduce the original filename from Crypt.exe and verify round-trip.
python3 tools/decode_filename.py artifacts/encrypted/Crypt.exe --roundtrip

# Extract the flag from the supplied recovered-PDF artifact and render its page.
python3 tools/extract_pdf_flag.py artifacts/derived/DrWeb_recovered.pdf \
  --render-dir work/pdf_pages

# Verify included artifacts and report the payload/PDF length caveat.
python3 tools/verify_artifacts.py .
