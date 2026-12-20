---
title: "eBEEF3.14f"
ctf: "DrWeb CTF"
date: 2026-12-12
category: reverse
difficulty: medium
points: N/A
flag_format: "DrWeb{...}"
author: "solcoteh"
---

# eBEEF3.14f

## Summary

The handout named `eBEEF3.14f.tar.gz` is actually a GPG-symmetrically-encrypted tar archive. Inside is a
Linux ELF binary, `flag_guard`, which loads an **embedded eBPF program** that hooks the `openat`/`read`/`close`
syscalls and hides a flag from anyone reading `flag.txt`. The flag is not stored in the file: the loader patches
the BPF `.rodata` map at runtime, overwriting a decoy with the real 24-byte permutation-XOR key material. Dumping
the live BPF maps with `bpftool` and inverting `user[i] = c1[i] XOR c2[perm[i]]` reveals the flag.

## Solution

### Step 1: Unpack the archive

The file signature is `8C 0D 04 09` — an OpenPGP symmetric-encrypted packet, not a gzip header. Decrypt with the
given password, then extract:

```bash
gpg --batch --pinentry-mode loopback --passphrase drweb -o file.tar.gz -d eBEEF3.14f.tar.gz
tar -xzf file.tar.gz          # -> flag_guard (ELF 64-bit, stripped, links libbpf)
```

### Step 2: Find the embedded eBPF object

`strings` shows `flag_guard_bpf`, `flag_gua.rodata`, `flag.txt` and "I was born to hide a flag from the eyes of
mortals". Scanning for a nested ELF magic finds a second ELF at file offset `0x51010` with
`e_machine = 247 (EM_BPF)` — the compiled BPF object embedded by the libbpf skeleton.

Its `.rodata` holds, in order: `flag.txt`, a length `0x18`, a **24-byte decoy ciphertext**, the success message
`NOOOOOOOOO!YOU FOUND IT!`, a 24-entry byte table (the permutation), and a second 24-byte table.

The BPF logic (`sneaky_peek`/`sneaky_check`/`sneaky_change`, tail-call chained) is:

```
user[i] = c1[i] XOR c2[perm[i]]      for i in 0..23
```

`c2` (`bnhnf`) and `perm` are static in `.rodata`, but `c1` (`xgfgsfg`, at map offset 0) is **patched by the
loader at runtime** — the static bytes are a decoy that decodes to `I tricked you,but where?`.

### Step 3: Dump the live map and recover the flag

Run the guard as root (needs BPF), then read array map `flag_gua.rodata` (id 51). Runtimes require a kernel
with BPF enabled; `bpftool` is enough.

```bash
sudo ./flag_guard &            # prints "Successfully started!"
bpftool map dump id 51
```

```python
#!/usr/bin/env python3
# Values from the live map dump (map "flag_gua.rodata", id 51).
# c1 (xgfgsfg) is at offset 0..23; bnhnf and perm are also present in the
# static .rodata of the embedded BPF object at file offset 0x51010.
u8 = lambda v: v & 0xff

c1 = [-77, 67, -2, -16, -105, -117, -106, -38,
      -93, 83, 9, 80, 5, 43, 4, 91,
      90, 101, -69, 103, -114, 119, -118, -92]

c2 = [125, -39, 47, -13, 23, 118, -87, 68,
      -11, -28, -72, 116, 53, -16, 97, -28,
      -107, -91, -4, 86, -9, 1, 49, 107]

perm = [20, 22, 6, 16, 8, 13, 17, 10,
        3, 12, 19, 14, 5, 11, 0, 23,
        2, 4, 9, 21, 18, 7, 15, 1]

flag = bytes(u8(c1[i]) ^ u8(c2[perm[i]]) for i in range(24))
print(flag.decode())
```

Output:

```
DrWeb{3bPf_1s_y0ur_fr3n}
```

### Verification

Writing that value to `flag.txt` while the guard runs makes `cat flag.txt` print
`NOOOOOOOOO!YOU FOUND IT!`, whereas any wrong value is returned unchanged — confirming the recovered secret is
the exact 24 bytes the BPF program compares against.

## Flag

```
DrWeb{3bPf_1s_y0ur_fr3n}
```
