#!/usr/bin/env python3
"""Decrypt the RAR3 AES layer, then let libarchive decompress the RAR stream.

This handles the password-protected RAR4 container in this challenge. It does
NOT decrypt the ransomware-encrypted file stored inside the archive.
"""
from __future__ import annotations

import argparse
import ctypes
import ctypes.util
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import stat
import struct
import tempfile
import zlib

import rarfile
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

RAR_FILE_PASSWORD = 0x0004
RAR_FILE_SALT = 0x0400


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def build_unencrypted_rar(source: Path, password: str, destination: Path) -> dict:
    raw = source.read_bytes()
    rf = rarfile.RarFile(str(source))
    infos = rf.infolist()
    if not infos:
        raise RuntimeError("RAR archive contains no entries")
    main_flags = struct.unpack_from("<H", raw, 10)[0]
    if main_flags & rarfile.RAR_MAIN_PASSWORD:
        raise RuntimeError("Encrypted RAR headers are not supported by this challenge script")

    encrypted_infos = [i for i in infos if i.is_file() and (i.flags & RAR_FILE_PASSWORD)]
    if not encrypted_infos:
        raise RuntimeError("No password-encrypted RAR3 file entries found")
    salts = {i.salt for i in encrypted_infos}
    if len(salts) != 1:
        raise RuntimeError("This script expects one common RAR3 salt")
    salt = next(iter(salts))
    key, iv = rarfile.rar3_s2k(password, salt)

    first_header = min(i.header_offset for i in infos)
    out = bytearray(raw[:first_header])
    records = []

    for info in infos:
        header = bytearray(raw[info.header_offset:info.header_offset + info.header_size])
        if len(header) != info.header_size:
            raise RuntimeError(f"Truncated header for {info.filename}")

        if info.is_dir():
            out.extend(header)
            continue

        packed = raw[info.data_offset:info.data_offset + info.compress_size]
        if len(packed) != info.compress_size:
            raise RuntimeError(f"Truncated packed data for {info.filename}")

        if info.flags & RAR_FILE_PASSWORD:
            if not (info.flags & RAR_FILE_SALT) or not info.salt:
                raise RuntimeError(f"Missing RAR3 salt for {info.filename}")
            if len(packed) % 16:
                raise RuntimeError(f"AES-CBC input length is not block-aligned: {info.filename}")
            decryptor = Cipher(algorithms.AES(key), modes.CBC(iv)).decryptor()
            packed = decryptor.update(packed) + decryptor.finalize()

            # RAR3 file header layout: 7-byte common header + 25-byte fixed
            # file header fields + filename, then optional 8-byte salt.
            if len(header) < 32:
                raise RuntimeError(f"Malformed RAR3 file header: {info.filename}")
            name_size = struct.unpack_from("<H", header, 26)[0]
            salt_offset = 32 + name_size
            if header[salt_offset:salt_offset + 8] != info.salt:
                raise RuntimeError(f"Salt position mismatch in {info.filename}")
            del header[salt_offset:salt_offset + 8]

            flags = struct.unpack_from("<H", header, 3)[0]
            flags &= ~(RAR_FILE_PASSWORD | RAR_FILE_SALT)
            struct.pack_into("<H", header, 3, flags)
            struct.pack_into("<H", header, 5, len(header))
            # RAR4 header CRC is the low 16 bits of CRC32(header[2:]).
            struct.pack_into("<H", header, 0, zlib.crc32(header[2:]) & 0xFFFF)

        out.extend(header)
        out.extend(packed)
        records.append({
            "name": info.filename,
            "unpacked_size_expected": info.file_size,
            "packed_size": info.compress_size,
            "crc32_expected": f"{info.CRC:08x}",
            "header_offset_original": info.header_offset,
            "header_size_original": info.header_size,
            "encrypted": bool(info.flags & RAR_FILE_PASSWORD),
        })

    end_offset = max(i.header_offset + i.header_size + i.compress_size for i in infos)
    out.extend(raw[end_offset:])
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(out)

    return {
        "archive_sha256": sha256(raw),
        "rar_version": "RAR4 container / RAR3 file encryption",
        "password": password,
        "salt": salt.hex(),
        "kdf": "RAR3 SHA-1 string-to-key; 16 * 0x4000 rounds",
        "aes": "AES-128-CBC",
        "aes_key": key.hex(),
        "aes_iv": iv.hex(),
        "patched_archive_sha256": sha256(bytes(out)),
        "patched_archive_size": len(out),
        "entries": records,
    }


def _load_libarchive():
    libname = ctypes.util.find_library("archive")
    if not libname:
        raise RuntimeError("libarchive shared library not found; install libarchive (e.g. libarchive13)")
    lib = ctypes.CDLL(libname)
    lib.archive_read_new.restype = ctypes.c_void_p
    lib.archive_read_support_filter_all.argtypes = [ctypes.c_void_p]
    lib.archive_read_support_filter_all.restype = ctypes.c_int
    lib.archive_read_support_format_all.argtypes = [ctypes.c_void_p]
    lib.archive_read_support_format_all.restype = ctypes.c_int
    lib.archive_read_open_filename.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_size_t]
    lib.archive_read_open_filename.restype = ctypes.c_int
    lib.archive_read_next_header.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_void_p)]
    lib.archive_read_next_header.restype = ctypes.c_int
    lib.archive_entry_pathname.argtypes = [ctypes.c_void_p]
    lib.archive_entry_pathname.restype = ctypes.c_char_p
    lib.archive_entry_filetype.argtypes = [ctypes.c_void_p]
    lib.archive_entry_filetype.restype = ctypes.c_uint
    lib.archive_entry_size.argtypes = [ctypes.c_void_p]
    lib.archive_entry_size.restype = ctypes.c_longlong
    lib.archive_read_data.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_size_t]
    lib.archive_read_data.restype = ctypes.c_longlong
    lib.archive_error_string.argtypes = [ctypes.c_void_p]
    lib.archive_error_string.restype = ctypes.c_char_p
    lib.archive_read_free.argtypes = [ctypes.c_void_p]
    lib.archive_read_free.restype = ctypes.c_int
    return lib


def decompress_with_libarchive(patched_rar: Path, output_dir: Path, expected: dict[str, dict]) -> list[dict]:
    lib = _load_libarchive()
    archive = lib.archive_read_new()
    if not archive:
        raise RuntimeError("archive_read_new failed")
    try:
        lib.archive_read_support_filter_all(archive)
        lib.archive_read_support_format_all(archive)
        rc = lib.archive_read_open_filename(archive, os.fsencode(patched_rar), 10240)
        if rc != 0:
            msg = lib.archive_error_string(archive)
            raise RuntimeError(f"libarchive open failed: {msg.decode(errors='replace') if msg else rc}")

        output_dir.mkdir(parents=True, exist_ok=True)
        root = output_dir.resolve()
        manifest = []
        while True:
            entry = ctypes.c_void_p()
            rc = lib.archive_read_next_header(archive, ctypes.byref(entry))
            if rc == 1:  # ARCHIVE_EOF
                break
            if rc != 0:
                msg = lib.archive_error_string(archive)
                raise RuntimeError(f"libarchive next_header failed: {msg.decode(errors='replace') if msg else rc}")

            raw_name = lib.archive_entry_pathname(entry)
            if not raw_name:
                raise RuntimeError("libarchive returned an entry without a pathname")
            name = raw_name.decode("utf-8", errors="replace")
            rel = PurePosixPath(name)
            target = (output_dir / Path(*rel.parts)).resolve()
            if target != root and root not in target.parents:
                raise RuntimeError(f"Unsafe path in archive: {name}")

            filetype = lib.archive_entry_filetype(entry)
            if stat.S_IFMT(filetype) == stat.S_IFDIR:
                target.mkdir(parents=True, exist_ok=True)
                continue

            target.parent.mkdir(parents=True, exist_ok=True)
            total = 0
            crc = 0
            with target.open("wb") as handle:
                buf = ctypes.create_string_buffer(65536)
                while True:
                    n = lib.archive_read_data(archive, buf, len(buf))
                    if n == 0:
                        break
                    if n < 0:
                        msg = lib.archive_error_string(archive)
                        raise RuntimeError(f"libarchive data read failed: {msg.decode(errors='replace') if msg else n}")
                    chunk = buf.raw[:n]
                    handle.write(chunk)
                    total += n
                    crc = zlib.crc32(chunk, crc)

            expected_record = expected.get(name.rstrip("/"))
            if expected_record is None:
                raise RuntimeError(f"Unexpected extracted entry: {name}")
            crc_hex = f"{crc & 0xffffffff:08x}"
            ok = total == expected_record["size"] and crc_hex == expected_record["crc32"]
            record = {
                "name": name,
                "size": total,
                "size_expected": expected_record["size"],
                "crc32": crc_hex,
                "crc32_expected": expected_record["crc32"],
                "sha256": sha256(target.read_bytes()),
                "verified": ok,
            }
            manifest.append(record)
            if not ok:
                raise RuntimeError(f"Size/CRC verification failed for {name}: {record}")

        return manifest
    finally:
        lib.archive_read_free(archive)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("-p", "--password", required=True)
    parser.add_argument("-o", "--out", type=Path, required=True)
    parser.add_argument("--keep-intermediate", action="store_true", help="keep patched unencrypted RAR in output directory")
    args = parser.parse_args()

    rf = rarfile.RarFile(str(args.archive))
    expected = {
        info.filename.rstrip("/"): {"size": info.file_size, "crc32": f"{info.CRC:08x}"}
        for info in rf.infolist() if info.is_file()
    }
    args.out.mkdir(parents=True, exist_ok=True)

    if args.keep_intermediate:
        patched = args.out / "rar_with_decrypted_compressed_streams.rar"
        details = build_unencrypted_rar(args.archive, args.password, patched)
        manifest = decompress_with_libarchive(patched, args.out, expected)
    else:
        fd, tmp_name = tempfile.mkstemp(prefix="rar3-patched-", suffix=".rar", dir=str(args.out))
        os.close(fd)
        patched = Path(tmp_name)
        try:
            details = build_unencrypted_rar(args.archive, args.password, patched)
            manifest = decompress_with_libarchive(patched, args.out, expected)
        finally:
            patched.unlink(missing_ok=True)

    report = {"container": details, "extracted_files": manifest}
    (args.out / "rar3_extraction_manifest.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    for item in manifest:
        print(f"[OK] {item['name']}: {item['size']} bytes, CRC32={item['crc32']}")
    print(f"[OK] extracted {len(manifest)} files into {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
