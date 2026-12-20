#!/usr/bin/env python3
"""Run the original challenge binary against the recovered flag (use a sandbox)."""
from pathlib import Path
import os
import stat
import subprocess
import sys

FLAG = "DrWeb2024{17_W45_th4t_5tup1d_d1ct}"


def main():
    binary = Path(sys.argv[1] if len(sys.argv) > 1 else "challenge/monty").resolve()
    if not binary.is_file():
        raise SystemExit(f"Binary not found: {binary}")
    binary.chmod(binary.stat().st_mode | stat.S_IXUSR)
    result = subprocess.run(
        [str(binary)],
        input=(FLAG + "\n").encode(),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=10,
        check=False,
    )
    output = result.stdout.decode("utf-8", "replace")
    print(output, end="")
    if result.returncode == 0 and FLAG in output and "Thanks god you uncovered the mystery!" in output:
        print("[+] Original binary accepted the recovered flag.")
    else:
        raise SystemExit(f"[-] Binary verification failed (exit={result.returncode}).")


if __name__ == "__main__":
    main()
