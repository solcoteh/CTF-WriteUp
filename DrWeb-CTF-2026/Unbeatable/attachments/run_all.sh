#!/usr/bin/env bash
set -euo pipefail

python scripts/decrypt_winzip_aes.py challenge/Unbeatable.zip drweb \
  --output challenge/unbeatable.prg
python scripts/extract_prg_artifacts.py challenge/unbeatable.prg \
  --out extracted
python scripts/solve.py 783BD680A7
