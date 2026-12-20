#!/usr/bin/env python3
"""Extract text/flag from the recovered PDF and optionally render its pages."""
from __future__ import annotations
import argparse
import re
from pathlib import Path
import fitz

FLAG_RE = re.compile(r"DrWeb2024\{[^}\r\n]+\}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pdf", type=Path)
    ap.add_argument("--render-dir", type=Path)
    args = ap.parse_args()

    with fitz.open(args.pdf) as doc:
        print(f"PDF version: {doc.metadata.get('format')}")
        print(f"Pages: {doc.page_count}")
        print(f"Producer: {doc.metadata.get('producer')}")
        print(f"ModDate: {doc.metadata.get('modDate')}")
        all_text = []
        if args.render_dir:
            args.render_dir.mkdir(parents=True, exist_ok=True)
        for number, page in enumerate(doc, start=1):
            text = page.get_text()
            all_text.append(text)
            print(f"--- Page {number} ---")
            print(text.rstrip())
            if args.render_dir:
                pix = page.get_pixmap(matrix=fitz.Matrix(1.5, 1.5), alpha=False)
                output = args.render_dir / f"page-{number:02d}.png"
                pix.save(output)
                print(f"[rendered] {output}")
        matches = FLAG_RE.findall("\n".join(all_text))
        if not matches:
            print("[!] No DrWeb2024{...} flag pattern found")
            return 2
        for flag in matches:
            print(f"FLAG: {flag}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
