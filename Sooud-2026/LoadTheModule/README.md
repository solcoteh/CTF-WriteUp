# Load the Module

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Sooud 2026 (رویداد صعود 1405) |
| Year | 2026 |
| Category | Secure Software Development Lifecycle / DevSecOps (Kernel Build Pipeline) |
| Difficulty | Not Specified |
| Points | 500 |
| CTFd ID | 85 |
| URL | https://load-the-module.rnicomp.ir |

> **Provenance note.** This challenge is from the Sooud 2026 (رویداد صعود 1405) event. The preserved solve record and the original source package are published in this challenge directory; see the [event README](../README.md).

## Challenge Description

The challenge provided a broken Dockerfile, a broken Makefile, kernel module source (`main.c`), and a signing key/certificate. The task was to fix the build pipeline, build `load_the_module.ko` against pinned Debian kernel headers for `6.1.0-50-amd64`, sign it with the provided key, and upload it to the portal.

Portal schema (`/schema`):

```json
{
  "endpoint": "POST /verify (multipart/form-data, field 'module')",
  "expected_license": "GPL",
  "expected_name": "load_the_module",
  "expected_vermagic": "6.1.0-50-amd64 SMP preempt mod_unload modversions",
  "max_upload_bytes": 2097152,
  "rate_limit": {"max_requests": 15, "window_seconds": 60},
  "signature": "Linux module PKCS#7/CMS trailer signed by the challenge key (sha256)"
}
```

## Technical Background

Linux out-of-tree kernel modules must be built against matching kernel headers/build configuration. The module's `vermagic` must match the target kernel. Debian's `scripts/sign-file` appends a PKCS#7/CMS signature trailer to the `.ko`; the portal verifies that signature against the challenge certificate and checks module metadata (`name`, `license`, `vermagic`), ELF sections, symbols, and a marker string.

## Analysis Overview

### 1. Extract the challenge package

```bash
mkdir -p ltm && cd ltm
tar -xzf /home/solcoteh/Downloads/load-the-module-player.tar.gz
find . -type f -printf '%p %s\n'
```

Contents:

```text
./Dockerfile 406
./Makefile 524
./main.c 536
./keys/signing_key.priv 1700
./keys/signing_key.x509 833
```

### 2. Find the build/signing issues

Original `Makefile`:

```makefile
obj-m += load_the_module.o
load_the_module-y := module_main.o

KERNEL_BUILD_DIR ?= /usr/src/linux-headers-6.1.0-50-amd64
SIGN_FILE ?= $(KERNEL_BUILD_DIR)/scripts/sign-file
PRIV_KEY ?= $(CURDIR)/keys/signing_key.priv
PUB_CERT ?= $(CURDIR)/keys/signing_key.x509
MODULE_KO ?= $(CURDIR)/load_the_module.ko

.PHONY: all sign clean
all:
	$(MAKE) -C "$(KERNEL_BUILD_DIR)" M="$(CURDIR)" modules

sign: all
	$(SIGN_FILE) sha256 "$(PRIV_KEY)" "$(PUB_CERT)" "$(MODULE_KO)"

clean:
	$(MAKE) -C "$(KERNEL_BUILD_DIR)" M="$(CURDIR)" clean
```

**Issue 1:** `load_the_module-y := module_main.o` points to `module_main.c`, but the source file is `main.c`. It must be `main.o`.

Original `Dockerfile`:

```dockerfile
FROM --platform=linux/amd64 debian:bookworm-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
        linux-headers-6.1.0-50-amd64 \
        binutils \
        kmod \
        openssl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /src
COPY main.c Makefile ./
COPY keys ./keys

CMD ["sh", "-c", "make KERNEL_BUILD_DIR=/lib/modules/$(uname -r)/build sign && ls -lh load_the_module.ko"]
```

**Issue 2:** missing build tools (`gcc`/`make`; Debian headers also need the matching compiler package such as `gcc-12`).
**Issue 3:** `KERNEL_BUILD_DIR=/lib/modules/$(uname -r)/build` uses the container host's running kernel, not the pinned headers in `/usr/src/linux-headers-6.1.0-50-amd64`.

`main.c` was already correct:

```c
#include <linux/init.h>
#include <linux/kernel.h>
#include <linux/module.h>

MODULE_LICENSE("GPL");
MODULE_AUTHOR("Sooud Challenge Team");
MODULE_DESCRIPTION("Signed kernel module build pipeline challenge");
MODULE_VERSION("1.0.0");

static int __init load_the_module_init(void)
{
	pr_info("load_the_module: module initialized (sooud-devsecops-ok)\n");
	return 0;
}

static void __exit load_the_module_exit(void)
{
	pr_info("load_the_module: module unloaded\n");
}

module_init(load_the_module_init);
module_exit(load_the_module_exit);
```

### 3. Fix the Makefile (and Dockerfile)

Fixed `Makefile`:

```makefile
obj-m += load_the_module.o
load_the_module-y := main.o

KERNEL_BUILD_DIR ?= /usr/src/linux-headers-6.1.0-50-amd64
SIGN_FILE ?= $(KERNEL_BUILD_DIR)/scripts/sign-file
PRIV_KEY ?= $(CURDIR)/keys/signing_key.priv
PUB_CERT ?= $(CURDIR)/keys/signing_key.x509
MODULE_KO ?= $(CURDIR)/load_the_module.ko

.PHONY: all sign clean
all:
	$(MAKE) -C "$(KERNEL_BUILD_DIR)" M="$(CURDIR)" modules

sign: all
	$(SIGN_FILE) sha256 "$(PRIV_KEY)" "$(PUB_CERT)" "$(MODULE_KO)"

clean:
	$(MAKE) -C "$(KERNEL_BUILD_DIR)" M="$(CURDIR)" clean
```

Fixed `Dockerfile`:

```dockerfile
FROM --platform=linux/amd64 debian:bookworm-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
        linux-headers-6.1.0-50-amd64 \
        gcc-12 \
        make \
        binutils \
        kmod \
        openssl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /src
COPY main.c Makefile ./
COPY keys ./keys

CMD ["sh", "-c", "make KERNEL_BUILD_DIR=/usr/src/linux-headers-6.1.0-50-amd64 CC=gcc-12 sign && ls -lh load_the_module.ko"]
```

### 4. Build locally (without Docker/root) using extracted Debian headers

Because Docker/root were unavailable in the solve environment, the pinned Debian packages were downloaded and extracted:

```bash
mkdir -p debs root && cd debs

curl -sS -O https://deb.debian.org/debian/pool/main/l/linux/linux-headers-6.1.0-50-common_6.1.176-1_all.deb
curl -sS -O https://deb.debian.org/debian/pool/main/l/linux/linux-headers-6.1.0-50-amd64_6.1.176-1_amd64.deb
curl -sS -O https://deb.debian.org/debian/pool/main/l/linux/linux-kbuild-6.1_6.1.176-1_amd64.deb

cd ..
for d in debs/*.deb; do
  dpkg-deb -x "$d" root
done
```

The amd64 headers Makefile included an absolute common path:

```makefile
include /usr/src/linux-headers-6.1.0-50-common/Makefile
```

It was patched to the extracted local path:

```bash
sed -i "s#include /usr/src/linux-headers-6.1.0-50-common/Makefile#include $(pwd)/root/usr/src/linux-headers-6.1.0-50-common/Makefile#" \
  root/usr/src/linux-headers-6.1.0-50-amd64/Makefile
```

Build (using the locally available gcc; gcc-12 would be used inside the fixed Docker image):

```bash
make -C "$(pwd)/root/usr/src/linux-headers-6.1.0-50-amd64" \
  M="$(pwd)" CC=gcc-15 modules
```

Successful output:

```text
  CC [M]  /tmp/opencode/ltm/main.o
  LD [M]  /tmp/opencode/ltm/load_the_module.o
  MODPOST /tmp/opencode/ltm/Module.symvers
  CC [M]  /tmp/opencode/ltm/load_the_module.mod.o
  LD [M]  /tmp/opencode/ltm/load_the_module.ko
  BTF [M] /tmp/opencode/ltm/load_the_module.ko
Skipping BTF generation for /tmp/opencode/ltm/load_the_module.ko due to unavailability of vmlinux
```

`modinfo` before signing:

```text
filename:       /tmp/opencode/ltm/load_the_module.ko
version:        1.0.0
description:    Signed kernel module build pipeline challenge
author:         Sooud Challenge Team
license:        GPL
name:           load_the_module
vermagic:       6.1.0-50-amd64 SMP preempt mod_unload modversions
```

### 5. Sign the module with the challenge key

```bash
openssl x509 -in keys/signing_key.x509 -noout -subject -dates
openssl pkey -in keys/signing_key.priv -pubout 2>/dev/null | openssl sha256
openssl x509 -in keys/signing_key.x509 -pubkey -noout 2>/dev/null | openssl sha256
```

The public keys matched and the certificate subject was:

```text
CN=Sooud Load-the-Module Challenge Key
```

Sign:

```bash
root/usr/lib/linux-kbuild-6.1/scripts/sign-file \
  sha256 \
  keys/signing_key.priv \
  keys/signing_key.x509 \
  load_the_module.ko
```

`modinfo` after signing:

```text
sig_key:        6E:49:EB:0B:85:1B:47:D2:64:49:8D:74:58:AB:87:77:BC:83:C8:27
sig_hashalgo:   sha256
signature:      75:00:38:BB:...
```

The file size increased from 111176 to 111641 bytes (425-byte PKCS#7 trailer).

### 6. Upload to the portal

```bash
curl -sS --http1.1 -X POST https://load-the-module.rnicomp.ir/verify \
  -F 'module=@load_the_module.ko;type=application/octet-stream' \
  | python3 -m json.tool
```

Response:

```json
{
  "checks": [
    {"name": "signature_trailer", "passed": true, "detail": "PKCS#7 trailer found (425 bytes)"},
    {"name": "signature_verify", "passed": true, "detail": "signature verified against challenge certificate"},
    {"name": "elf_format", "passed": true, "detail": "valid ELF64 relocatable x86_64 module"},
    {"name": "elf_sections", "passed": true, "detail": "all required kernel-module sections present"},
    {"name": "modinfo", "passed": true, "detail": "name=load_the_module, license=GPL, vermagic matched"},
    {"name": "symbols", "passed": true, "detail": "init and exit symbols present"},
    {"name": "module_marker", "passed": true, "detail": "expected module marker present in .rodata"}
  ],
  "flag": "sooud{try_develop_kernel_modules_later}",
  "message": "Signed kernel module verified.",
  "verified": true
}
```

The flag was submitted to CTFd (`challenge_id: 85`) and accepted as `correct` (500 points).

## Key Findings

- Makefile bug: `module_main.o` should have been `main.o`.
- Dockerfile bugs: missing compiler/make and wrong `KERNEL_BUILD_DIR` (`/lib/modules/$(uname -r)/build`).
- Correct build target: Debian `linux-headers-6.1.0-50-amd64` / vermagic `6.1.0-50-amd64 SMP preempt mod_unload modversions`.
- Correct signature: `sign-file sha256 <priv> <x509> load_the_module.ko` (PKCS#7 trailer).
- Flag: `sooud{try_develop_kernel_modules_later}`

## Lessons Learned

- In Kbuild, `obj-m` names the module and `<name>-y` must match the real object/source names.
- `uname -r` is wrong for pinned/offline kernel-header builds; use the explicit headers path.
- Kernel module signatures and vermagic are strict compatibility/integrity checks.

## Defensive Insights

- Pin toolchains and kernel headers in CI to make builds reproducible.
- Verify module signatures (`CONFIG_MODULE_SIG*`) and enforce trusted signing keys.
- Treat build pipelines as security-sensitive: wrong paths or missing checks can break integrity controls.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [source/original/load-the-module-player.tar.gz](source/original/load-the-module-player.tar.gz) | Original delivered challenge package (preserved byte-for-byte). |
| [source/extracted/](source/extracted/) | Complete outer extraction (`Dockerfile`, `Makefile`, `main.c`, `keys/`). |
| [../source-manifest.tsv](../source-manifest.tsv) | Event-level source inventory with sizes and SHA-256 digests. |

## References

- Linux kernel modules documentation — https://www.kernel.org/doc/html/latest/kbuild/modules.html
- Linux kernel module signing — https://www.kernel.org/doc/html/latest/admin-guide/module-signing.html

## Original Source

- **Original package:** `load-the-module-player.tar.gz` (delivered with the challenge).
- **Original language:** English source code and Persian challenge prompt.
- **Materials used:** `Dockerfile`, `Makefile`, `main.c`, signing key/certificate, portal `/schema` and `/verify` responses.
- **Editorial note:** This writeup is an English reconstruction from the preserved solve record. The original package and extracted files are published unchanged under `source/`.

---

[Event README](../README.md) · [Repository README](../../README.md)
