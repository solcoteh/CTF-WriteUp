#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT"

python3 scripts/extract_winzip_aes.py input/WeNeedYOU.zip drweb -o input/quiz.apk
python3 scripts/extract_hidden_hint.py input/quiz.apk -o analysis/hidden_hint_ru.txt
python3 scripts/rebuild_outbd.py input/quiz.apk -o output/outBd.db --key-output output/effective_key.bin
python3 scripts/solve_flag.py output/outBd.db | tee output/solve.log
awk -F": " '/\[\+\] FLAG:/ { print $2 }' output/solve.log > output/flag.txt
