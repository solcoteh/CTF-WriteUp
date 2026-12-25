# Riddle Registry

## Overview

- **Category:** Forensics
- **Difficulty:** Easy
- **Event:** picoMini by CMU-Africa
- **Author:** Prince Niyonshuti N.

## Description

The challenge provides a PDF file named `confidential.pdf`.

## Solution

Download and inspect the PDF metadata:

```bash
curl -sS -o confidential.pdf "https://challenge-files.cylabacademy.net/library/1d073b2830cd8e8e6fb24a8bab184a91b61a25bea90c1d93530e92fe8a368e61/confidential.pdf"
pdfinfo confidential.pdf
```

Output (relevant fields):

```text
Author:          YWNhZGVteXtwdXp6bDNkX20zdGFkYXRhX2YwdW5kIV82MDZhMGJhOX0=
Producer:        PyPDF2
```

The `Author` field looks like Base64. Decode it:

```bash
echo 'YWNhZGVteXtwdXp6bDNkX20zdGFkYXRhX2YwdW5kIV82MDZhMGJhOX0=' | base64 -d
```

Output:

```text
academy{puzzl3d_m3tadata_f0und!_606a0ba9}
```

## Flag

```text
academy{puzzl3d_m3tadata_f0und!_606a0ba9}
```

## What We Learned

- PDF metadata fields (Author, Producer, Title, Subject, etc.) can hide data.
- `pdfinfo`, `exiftool`, and `strings` are good first checks for document forensics.
- Base64-encoded strings are common in easy metadata challenges.
