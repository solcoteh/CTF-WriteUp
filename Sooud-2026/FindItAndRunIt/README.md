# Find It and Run It

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Sooud 2026 (رویداد صعود 1405) |
| Year | 2026 |
| Category | Reverse Engineering / Container Forensics (analytical) |
| Difficulty | Not Specified |
| Points | 300 |
| CTFd ID | Not Specified |
| URL | https://load-the-module.rnicomp.ir/ (URL field shown on platform; the downloaded artifact was `image.tar.gz`) |

> **Provenance note.** This challenge is from the Sooud 2026 (رویداد صعود 1405) event. The preserved solve record and the original OCI image archive are published in this challenge directory; see the [event README](../README.md).

## Challenge Description

The challenge provided a Docker/OCI image (`image.tar.gz`) that contained a hidden static executable but no shell. The task was to extract the image, locate the executable, run it in a suitable environment, and recover the admin flag from the SQLite database it created.

## Technical Background

An OCI image archive contains `index.json`, `manifest.json`, `oci-layout`, and blob objects. Layer blobs are typically gzip-compressed tar files containing the filesystem. A statically linked stripped ELF can still be inspected with `file`, `readelf`, `strings`, and `objdump`. In this challenge, the binary performed a container-environment check before initializing `/tmp/.sys_registry.db`.

## Analysis Overview

### 1. Inspect the image archive

```bash
ls -lh /home/solcoteh/Downloads/image.tar.gz
file /home/solcoteh/Downloads/image.tar.gz
tar -tzvf /home/solcoteh/Downloads/image.tar.gz | head -n 50
```

The archive contained OCI layout files and blobs:

```text
blobs/sha256/01f11091e9ab7da4d670200fe48d790f7ab057c34191858dbcd492cdfec138ab
blobs/sha256/2760ce2fac2b3237726b10104db7de797574db90aaea6e544564d5f35ddaf166
blobs/sha256/51be62438c92f204b7c55856613e6c662fa18dd8fa83c1c910ee971c34c9c90e
blobs/sha256/7119dcc433def43e5dc0fedce4060ee121e81316b04073cf17efb751eb7905a2
blobs/sha256/d51a57a24f45a2fe9a49c50bf793ee3b72c31cae59d457b99d9e71e2c46f5279
blobs/sha256/e3bf61383ef5ff1d063871a1902353dc1b19eb2df5541387421c1c5e04137a03
blobs/sha256/fc8cf37dba002cf417cd87c76d1ce796b9fc79b22fc616cee30f12386a904c34
index.json
manifest.json
oci-layout
```

`manifest.json` identified the image as `find-it-and-run-it:latest` and the layer as blob `...7119dcc4...`.

### 2. Extract the layer and locate the executable

```bash
mkdir -p /tmp/opencode/findrun/image/rootfs
tar -xzf /tmp/opencode/findrun/image/blobs/sha256/7119dcc433def43e5dc0fedce4060ee121e81316b04073cf17efb751eb7905a2 \
  -C /tmp/opencode/findrun/image/rootfs

find /tmp/opencode/findrun/image/rootfs -printf '%y %m %s %p -> %l\n' | sort
```

Result:

```text
f 555 1916040 rootfs/usr/lib/systemd/system-update-daemon
f 644 0 rootfs/.dockerenv
```

The hidden executable was:

```text
/usr/lib/systemd/system-update-daemon
```

### 3. Inspect the binary

```bash
B=/tmp/opencode/findrun/image/rootfs/usr/lib/systemd/system-update-daemon
file "$B"
sha256sum "$B"
readelf -h "$B"
```

Key output:

```text
ELF 64-bit LSB executable, x86-64, version 1 (SYSV), statically linked, BuildID[sha1]=a4a41a9a74a7de82693709dc46fbe41ba91efec4, stripped
```

Interesting strings:

```text
/tmp/.sys_registry.db
Could not open database
Database initialized
Runtime environment validation failed.
CHALLENGE_CONTAINER
find-it-and-run-it-v1
/.dockerenv
/proc/1/cgroup
/proc/self/cgroup
docker
containerd
kubepods
```

Disassembly inspection (`objdump`) showed the main logic checked for `/.dockerenv`, `CHALLENGE_CONTAINER=find-it-and-run-it-v1`, or container markers in cgroup files, then initialized `/tmp/.sys_registry.db` and printed `Database initialized`.

### 4. Run it in a minimal sandboxed rootfs

A minimal rootfs containing the binary and `/.dockerenv` was prepared and run with bubblewrap:

```bash
R=/tmp/opencode/findrun/chroot
rm -rf "$R"
mkdir -p "$R/usr/lib/systemd" "$R/tmp" "$R/dev" "$R/proc" "$R/etc"

cp /tmp/opencode/findrun/image/rootfs/usr/lib/systemd/system-update-daemon \
   "$R/usr/lib/systemd/system-update-daemon"
chmod 755 "$R/usr/lib/systemd/system-update-daemon"
touch "$R/.dockerenv"

timeout 5 bwrap --bind "$R" / --proc /proc --dev /dev \
  --setenv CHALLENGE_CONTAINER find-it-and-run-it-v1 \
  --unshare-all --die-with-parent \
  /usr/lib/systemd/system-update-daemon </dev/null
```

Output:

```text
Database initialized
```

The database was created at:

```text
/tmp/opencode/findrun/chroot/tmp/.sys_registry.db
```

### 5. Read the SQLite database

```bash
python3 - <<'PY'
import sqlite3
p = '/tmp/opencode/findrun/chroot/tmp/.sys_registry.db'
con = sqlite3.connect(p)
cur = con.cursor()
print('tables:', cur.execute("select type,name,sql from sqlite_master").fetchall())
for (name,) in cur.execute("select name from sqlite_master where type='table'").fetchall():
    print('\nTABLE', name)
    print('cols:', cur.execute(f'pragma table_info("{name}")').fetchall())
    for r in cur.execute(f'select * from "{name}"').fetchall():
        print(repr(r))
con.close()
PY
```

Output:

```text
tables: [('table', 'users', 'CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT NOT NULL, password TEXT NOT NULL, role TEXT NOT NULL, flag TEXT)')]

TABLE users
cols: [(0, 'id', 'INTEGER', 0, None, 1), (1, 'username', 'TEXT', 1, None, 0), (2, 'password', 'TEXT', 1, None, 0), (3, 'role', 'TEXT', 1, None, 0), (4, 'flag', 'TEXT', 0, None, 0)]
(1, 'admin', 'disabled', 'administrator', 'rni{haha_great_you_found_it_congratulations}')
```

## Key Findings

- The image was an OCI archive for `find-it-and-run-it:latest`.
- Hidden executable: `/usr/lib/systemd/system-update-daemon` (statically linked, stripped ELF64).
- Runtime validation expected container markers (`/.dockerenv`, `CHALLENGE_CONTAINER=find-it-and-run-it-v1`, or cgroup docker/containerd/kubepods strings).
- It created `/tmp/.sys_registry.db` with an `admin` row containing the flag.
- Flag: `rni{haha_great_you_found_it_congratulations}`

## Lessons Learned

- OCI images can be inspected without Docker by unpacking `index.json`/`manifest.json` and the layer blobs.
- Stripped static binaries still leak useful behavior through strings and disassembly.
- When a binary expects a container, emulate the minimum required environment in an isolated sandbox.

## Defensive Insights

- Do not hide secrets in local binaries/databases shipped to untrusted users; assume they can be extracted.
- Container-detection checks are not a security boundary.
- Treat untrusted images/binaries as malicious: analyze in an isolated VM/sandbox.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [source/original/image.tar.gz](source/original/image.tar.gz) | Original OCI image archive (preserved byte-for-byte). |
| [source/extracted/](source/extracted/) | Complete outer extraction of the OCI archive. |
| [source/unpacked/oci_layer_7119dcc4/](source/unpacked/oci_layer_7119dcc4/) | Unpacked filesystem layer containing the hidden executable. |
| [../source-manifest.tsv](../source-manifest.tsv) | Event-level source inventory with sizes and SHA-256 digests. |

## References

- OCI Image Spec — https://github.com/opencontainers/image-spec
- Bubblewrap (`bwrap`) — https://github.com/containers/bubblewrap
- SQLite — https://www.sqlite.org/docs.html

## Original Source

- **Original package:** `image.tar.gz` (delivered with the challenge).
- **Original language/context:** Persian challenge prompt.
- **Materials used:** OCI manifest/index, extracted layer, `system-update-daemon` binary, and the generated SQLite database.
- **Editorial note:** This writeup is an English reconstruction from the preserved solve record. The original image archive and extracted/unpacked artifacts are published unchanged under `source/`.

---

[Event README](../README.md) · [Repository README](../../README.md)
