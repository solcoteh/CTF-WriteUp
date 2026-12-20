#!/usr/bin/env python3
"""Verify challenge artifacts, archive CRCs, recovered filename, and PDF text."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import re
import zlib
import fitz
import rarfile

FLAG = "DrWeb2024{aNy_CryPt0_SchEmE_can_bE_Br0keN_dUe_2_wEAk_keY$,1sn'T_iT?}"
EXPECTED = {
    "encrypted/Crypt.exe": (218112, "18c70d02"),
    "encrypted/pQo1eyYCrZfv0ndQhPPDSBqLStF39GKaO2RzHPVa-QWkW0==.encrypted": (719270, "0502bd36"),
    "readme.txt": (69, "a74adc1f"),
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    art = root / "artifacts"
    archive = art / "Readme.txt.rar"
    extracted_root = art
    errors = []

    print("[1] Archive listing / CRC metadata")
    rf = rarfile.RarFile(str(archive))
    for info in rf.infolist():
        if not info.is_file():
            continue
        expected = EXPECTED.get(info.filename)
        if expected is None:
            errors.append(f"unexpected archive entry: {info.filename}")
            continue
        path = extracted_root / info.filename
        if not path.exists():
            errors.append(f"missing extracted artifact: {path}")
            continue
        data = path.read_bytes()
        size_ok = len(data) == expected[0] == info.file_size
        crc = f"{zlib.crc32(data) & 0xffffffff:08x}"
        crc_ok = crc == expected[1] == f"{info.CRC:08x}"
        print(f"{'[OK]' if size_ok and crc_ok else '[FAIL]'} {info.filename}: size={len(data)} CRC32={crc}")
        if not (size_ok and crc_ok):
            errors.append(f"size/CRC mismatch: {info.filename}")

    print("\n[2] PE and payload signatures")
    exe = art / "encrypted/Crypt.exe"
    payload = art / "encrypted/pQo1eyYCrZfv0ndQhPPDSBqLStF39GKaO2RzHPVa-QWkW0==.encrypted"
    if exe.read_bytes()[:2] == b"MZ":
        print("[OK] Crypt.exe starts with MZ")
    else:
        errors.append("Crypt.exe missing MZ signature")
    tail = payload.read_bytes()[-32:]
    print(f"[INFO] payload trailer (last 32 bytes): {tail.hex()}")

    print("\n[3] Recovered PDF text")
    pdf = art / "derived/DrWeb_recovered.pdf"
    try:
        with fitz.open(pdf) as doc:
            text = "\n".join(page.get_text() for page in doc)
            matches = re.findall(r"DrWeb2024\{[^}\r\n]+\}", text)
            print(f"[INFO] pages={doc.page_count}, PDF={doc.metadata.get('format')}, is_repaired={doc.is_repaired}")
            for match in matches:
                print(f"[OK] extracted: {match}")
            if FLAG not in matches:
                errors.append("expected flag not found in recovered PDF")
    except Exception as exc:
        errors.append(f"PDF open failed: {exc}")

    print("\n[4] Payload/PDF length consistency")
    expected_plain_len = len(payload.read_bytes()) - 32
    recovered_pdf_len = pdf.stat().st_size
    print(f"payload size: {payload.stat().st_size}")
    print(f"payload minus 32-byte trailer: {expected_plain_len}")
    print(f"provided recovered PDF size: {recovered_pdf_len}")
    if expected_plain_len != recovered_pdf_len:
        print("[WARN] Length mismatch: this package does not prove byte-for-byte decryption of the payload into this PDF.")

    print("\n[5] SHA-256")
    for p in [archive, exe, payload, art / "readme.txt", pdf]:
        print(f"{sha256(p)}  {p.relative_to(root)}")

    if errors:
        print("\n[FAIL] Verification issues:")
        for err in errors:
            print(f" - {err}")
        return 1
    print("\n[OK] All defined artifact checks passed; see the length warning above for the decryption-provenance limitation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
