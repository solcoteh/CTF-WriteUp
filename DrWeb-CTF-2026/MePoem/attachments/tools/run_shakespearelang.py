#!/usr/bin/env python3
"""Run MePoem's Shakespeare Programming Language program and verify the flag.

Uses the pure-Python ``shakespearelang`` interpreter (tested with 1.0.0), so no
C toolchain, ``spl2c`` or ``libspl`` is required.  The interpreter writes the
play's output to stdout; this runner captures it and asserts that it is exactly
the 49-character flag.

Install the dependency with:
    python -m pip install -r requirements-spl.txt

Usage:
    python run_shakespearelang.py [script.txt]
"""
from __future__ import annotations

import argparse
import contextlib
import hashlib
import io
import sys
from pathlib import Path

EXPECTED_FLAG = "DrWeb2024{w3b_or_n07_70_w3b_7h4t_1s_7he_qu3st10n}"
DEFAULT_SCRIPT = Path(__file__).resolve().parents[1] / "source" / "script.txt"


def run_play(source: str) -> str:
    """Interpret an SPL program and return everything it printed."""
    try:
        from shakespearelang import Shakespeare
    except ImportError as exc:
        raise SystemExit(
            "Missing dependency. Install it with: python -m pip install -r requirements-spl.txt"
        ) from exc

    play = Shakespeare(source)
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        play.run()
    return output.getvalue()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("script", nargs="?", type=Path, default=DEFAULT_SCRIPT)
    args = parser.parse_args()

    raw = args.script.read_bytes()
    source = raw.decode("utf-8")
    import shakespearelang
    try:
        from importlib.metadata import version
        interpreter_version = version("shakespearelang")
    except Exception:
        interpreter_version = "unknown"
    print(f"shakespearelang    : {interpreter_version}")
    print(f"script SHA-256     : {hashlib.sha256(raw).hexdigest()}")
    flag = run_play(source)
    print(f"interpreter output : {flag!r}")
    print(f"output length      : {len(flag)}")
    if flag != EXPECTED_FLAG:
        print(f"expected           : {EXPECTED_FLAG!r}", file=sys.stderr)
        return 1
    print(f"[+] flag verified  : {flag}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
