#!/usr/bin/env bash
set -euo pipefail
SAMPLE="${1:-input/not_a_stealer.exe}"
mkdir -p evidence
python3 scripts/analyze_pe.py "$SAMPLE" | tee evidence/pe_analysis.txt
python3 scripts/extract_strings.py "$SAMPLE" --out evidence
python3 scripts/recover_flag.py "$SAMPLE" | tee evidence/flag_recovery.txt
python3 scripts/verify_hashes.py "$SAMPLE" | tee evidence/verify_hashes.txt
if command -v objdump >/dev/null 2>&1; then
  objdump -d -Mintel "$SAMPLE" > evidence/full_disassembly.txt
  echo "[+] Full disassembly written to evidence/full_disassembly.txt"
else
  echo "[!] objdump not found; skipping full disassembly"
fi
