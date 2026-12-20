#!/usr/bin/env python3
"""Run the four static-reconstruction scripts against the packaged artifacts."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = [
    ("stage 1 / Brainfuck", "stage1_brainfuck.py", ROOT / "artifacts/extracted/stage1/emutreshka"),
    ("stage 2 / RC4", "stage2_rc4.py", ROOT / "artifacts/extracted/stage2/quiz"),
    ("stage 3 / Salsa20", "stage3_salsa20.py", ROOT / "artifacts/extracted/stage3/olala"),
    ("stage 4 / wyhash64", "stage4_wyhash.py", ROOT / "artifacts/extracted/stage4/almost"),
]
for label, script, artifact in SCRIPTS:
    print(f"\n===== {label} =====")
    cmd = [sys.executable, str(ROOT / "scripts" / script), str(artifact)]
    if script == "stage4_wyhash.py":
        cmd += ["--all"]
    subprocess.run(cmd, check=True)
