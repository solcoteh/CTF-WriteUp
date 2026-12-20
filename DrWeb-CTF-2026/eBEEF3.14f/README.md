# eBEEF3.14f

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Dr.Web CTF 2026 (1405 edition) |
| Year | 2026 |
| Category | Reverse Engineering — Linux eBPF (analytical; source front matter lists `reverse`) |
| Difficulty | Medium |

> **Provenance note.** The front matter of the source write-up records `ctf: "DrWeb CTF"`, `date: 2026-12-12`, `category: reverse`, and `difficulty: medium`. The event-year attribution follows the event provenance note. The `DrWeb{...}` flag wrapper is the format given for this challenge. It does not prove the event year. See the [event README](../README.md).

## Challenge Description

The handout is named `eBEEF3.14f.tar.gz`, but its content is not gzip. The file starts with the OpenPGP symmetric-encryption signature `8C 0D 04 09`. With the challenge password `drweb`, it decrypts to a tar archive. The archive contains a stripped Linux ELF binary named `flag_guard`.

`flag_guard` loads an embedded **eBPF** program into the kernel. eBPF is a way to run small programs inside the Linux kernel. The BPF program hooks the `openat`, `read`, and `close` system calls and hides the contents of `flag.txt`. The flag is not stored as-is on disk. The loader patches the BPF `.rodata` map at runtime. It replaces a decoy 24-byte value with the real permutation-XOR key material. Recover the live map and invert the BPF check, and you get the flag. Its format is `DrWeb{...}`.

## Technical Background

- **OpenPGP symmetric encryption.** The `.tar.gz` extension is a disguise. You must decrypt the outer layer with GPG-compatible tooling before you can read the tar archive.
- **libbpf skeleton.** `flag_guard` statically embeds a compiled BPF object inside its own ELF image. If you scan for a nested ELF header, you find a second ELF object at file offset `0x51010` with `e_machine = 247` (`EM_BPF`).
- **eBPF tail calls.** The BPF program is split into three functions that are chained with tail calls: `sneaky_peek`, `sneaky_check`, and `sneaky_change`. They intercept VFS read paths and substitute the output when the target file is `flag.txt`.
- **Runtime map patching.** The BPF `.rodata` map contains a 24-byte array, a 24-entry permutation, and a second 24-byte table. At runtime, the loader overwrites the first table with BPF map updates. So if you read only the static `.rodata`, you get a decoy.
- **Map access.** While the guard is running, `bpftool` can dump the live `flag_gua.rodata` array map (id 51). This shows the patched array.

## Analysis Overview

1. **Unpack the handout.** Decrypt `eBEEF3.14f.tar.gz` with GPG in loopback mode, using password `drweb`:

   ```bash
   gpg --batch --pinentry-mode loopback --passphrase drweb \
       -o file.tar.gz -d eBEEF3.14f.tar.gz
   tar -xzf file.tar.gz
   ```

   The extracted file is `flag_guard`. It is a stripped 64-bit Linux ELF that links libbpf.

2. **Locate the embedded BPF object.** Strings inside `flag_guard` include `flag_guard_bpf`, `flag_gua.rodata`, `flag.txt`, and the message `I was born to hide a flag from the eyes of mortals`. If you search the ELF for nested ELF magic, you find the BPF object at file offset `0x51010`. Its ELF header reports `EM_BPF` (`247`).

3. **Inspect the BPF `.rodata` and logic.** The `.rodata` map contains these items in order: the target filename `flag.txt`, a length value `0x18` (24), a 24-byte ciphertext/key array, the success message `NOOOOOOOOO!YOU FOUND IT!`, a 24-entry permutation table, and a second 24-byte table. Reversing the chained BPF functions shows that the hidden content `user` is checked against:

   ```text
   user[i] = c1[i] XOR c2[perm[i]]      for i = 0..23
   ```

   Here `c2` (`bnhnf` in the source analysis) and `perm` are static in `.rodata`. `c1` (`xgfgsfg`) is at map offset 0 and is patched at runtime. If you use the static `.rodata` bytes for `c1`, you get the decoy message `I tricked you,but where?`. This confirms that the patched array is required.

   The patch values can still be recovered statically. In `flag_guard`'s `.text`, the code at VA `0x1b302`–`0x1b334` loads three 8-byte immediates and stores them at `[rdi+0x12c8]`, `[rdi+0x12d0]` and `[rdi+0x12d8]`:

   ```text
   0xda968b97f0fe43b3  0x5b042b05500953a3  0xa48a778e67bb655a
   ```

   Written little-endian, these are the 24 runtime `c1` bytes `b343fef0978b96daa3530950052b045b5a65bb678e778aa4`.

4. **Cross-check against the live map (optional).** On a BPF-capable kernel, run the guard as root and dump the map. This confirms the static extraction:

   ```bash
   sudo ./flag_guard &
   bpftool map dump id 51
   ```

   The guard prints `Successfully started!`. Map id 51, named `flag_gua.rodata`, matches the three immediates above byte-for-byte. The source analysis recorded these live arrays:

   ```python
   c1 = [-77, 67, -2, -16, -105, -117, -106, -38,
         -93, 83, 9, 80, 5, 43, 4, 91,
         90, 101, -69, 103, -114, 119, -118, -92]
   c2 = [125, -39, 47, -13, 23, 118, -87, 68,
         -11, -28, -72, 116, 53, -16, 97, -28,
         -107, -91, -4, 86, -9, 1, 49, 107]
   perm = [20, 22, 6, 16, 8, 13, 17, 10,
           3, 12, 19, 14, 5, 11, 0, 23,
           2, 4, 9, 21, 18, 7, 15, 1]
   ```

5. **Invert the check.** Convert each signed entry to an unsigned byte. XOR `u8(c1[i])` with `u8(c2[perm[i]])` for `i = 0..23`. Then decode the resulting 24 bytes:

   ```text
   DrWeb{3bPf_1s_y0ur_fr3n}
   ```

   The compact solver for the source-recorded values is saved in [attachments/solve.py](attachments/solve.py). [attachments/solve_static.py](attachments/solve_static.py) does the complete derivation without running anything. It extracts `c1` from the loader immediates and `c2`/`perm` from the embedded BPF object. Then it inverts the check, validates the decoy, and asserts the flag. A summary is recorded in [attachments/evidence/static_derivation.json](attachments/evidence/static_derivation.json).

6. **Confirm against the guard.** The source write-up reports this: while the guard is running, write the recovered 24-byte value to `flag.txt`. Then `cat flag.txt` prints `NOOOOOOOOO!YOU FOUND IT!`. An incorrect value is passed through unchanged. This confirms that the recovered bytes are exactly the 24 bytes the BPF comparison expects.

## Key Findings

- **Flag:** `DrWeb{3bPf_1s_y0ur_fr3n}`
- **Handout disguise:** `eBEEF3.14f.tar.gz` is OpenPGP symmetric-encrypted data, not a gzip stream
- **Embedded BPF object:** second ELF at file offset `0x51010`, `e_machine = 247` (`EM_BPF`)
- **Runtime map:** `flag_gua.rodata`, array map id 51
- **Static `c1` patch:** three immediates at VA `0x1b302`–`0x1b334` of `flag_guard` → `b343fef0978b96daa3530950052b045b5a65bb678e778aa4`
- **Decoy plaintext:** static `.rodata` `c1` bytes decode to `I tricked you,but where?`
- **Check formula:** `user[i] = c1[i] XOR c2[perm[i]]` for 24 bytes
- **Verification behaviour:** correct `flag.txt` content is replaced with `NOOOOOOOOO!YOU FOUND IT!`; wrong content is returned unchanged

## Lessons Learned

- Always check file signatures instead of trusting extensions. OpenPGP, gzip, and tar layers can be nested or disguised.
- User-space binaries can carry embedded kernel objects. Scanning for nested ELF headers is a quick way to find BPF objects in libbpf skeletons.
- Runtime-patched data is not automatically opaque. The loader must contain the values (or the recipe for them), so finding the patch code often recovers them statically. A live map dump is still a useful cross-check.
- If a decoy decodes to a clear message, that is a strong signal. It means the static data is intentionally misleading, not that the analysis is wrong.
- Checking a recovered secret against the target's own verification path is better evidence than relying on formatting alone.

## Defensive Insights

- eBPF programs are powerful kernel-level interception mechanisms. Loading them requires privileged access. So root-level runtime inspection tools such as `bpftool` are part of a defensive analyst's toolkit.
- Data hidden only inside an eBPF `.rodata` map can still be seen through standard map-dump APIs. Kernel-level hiding makes casual inspection harder, but it is not a secure place to store secrets.
- Security monitoring should watch for unexpected BPF program loads and tail-call chains that hook file-system syscalls. This is especially important when they filter syscall arguments for specific filenames.
- When you analyse untrusted ELF files with embedded BPF, do static extraction first. Run the loader only in an isolated, disposable virtual machine with the minimum capabilities needed.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [attachments/solve.py](attachments/solve.py) | Inverts `user[i] = c1[i] XOR c2[perm[i]]` using live map values and prints the decoy comparison |
| [attachments/solve_static.py](attachments/solve_static.py) | Full static derivation from `flag_guard` and the embedded BPF object |
| [attachments/evidence/static_derivation.json](attachments/evidence/static_derivation.json) | Extracted tables, decoy plaintext and flag |
| [source/](source/) | Original package, full extracted source tree, and recursively unpacked nested archives; file inventory in [source-manifest.tsv](../source-manifest.tsv) |
| [assets/.gitkeep](assets/.gitkeep) | Placeholder; the challenge supplied no image assets |

The original PGP-encrypted archive `eBEEF3.14f.tar.gz` is published under [source/](source/) (password `drweb`). So are the complete extracted package and the decrypted archive with the unpacked `flag_guard` ELF binary.

## References

- [Linux kernel documentation — BPF](https://docs.kernel.org/bpf/)
- [libbpf repository](https://github.com/libbpf/libbpf)
- [bpftool repository](https://github.com/libbpf/bpftool)
- [GNU Privacy Guard — `gpg` manual](https://www.gnupg.org/documentation/manuals/gnupg/)

## Original Source

- **Original package:** `eBEEF3.14f_Writeup/` (source archive `eBEEF3.14f_Writeup.zip`).
- **Original language:** English.
- **Materials used:** the source package's `writeup.md` and `solve.py`.
- **Editorial note:** This is a standardized English rewrite using the repository's common template. Map id, offsets, and the verification message come from the source write-up. The runtime `c1` table is also derived statically from the loader's patch immediates, and it is checked against the source-recorded live dump. The original files are unchanged in the source archive and are published under `source/`, including the encrypted archive and ELF binary.
