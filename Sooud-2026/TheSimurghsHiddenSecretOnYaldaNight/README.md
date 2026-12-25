# The Simurgh's Hidden Secret on Yalda Night

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Sooud 2026 (رویداد صعود 1405) |
| Year | 2026 |
| Category | Digital Forensics (Image Metadata / EXIF) |
| Difficulty | Not Specified |
| Points | 100 |
| CTFd ID | Not Specified |
| URL / File Link | https://rnicomp.ir/files/9fd61beb8d2c307b9e0146d580fdc229/simorgh_yalda.jpeg?token=<redacted> (original event link) |

> **Provenance note.** This challenge is from the Sooud 2026 (رویداد صعود 1405) event. The preserved solve record and the original image are published in this challenge directory; see the [event README](../README.md).

## Challenge Description

The challenge provided a Simurgh/Yalda-themed image and hinted that a hidden message was inside it. The visible image looked normal; the hidden data was in the image metadata (EXIF).

## Technical Background

JPEG files can carry EXIF metadata fields such as `ImageDescription`, `UserComment`, `Artist`, and `Copyright`. These fields are not visible in the rendered image but are easy to inspect with tools like `file`, `exiftool`, or `strings`.

## Analysis Overview

### 1. Download the image

The original event link contained a user-specific token; it is redacted here. The downloaded file was saved as `simorgh_yalda.jpeg`.

```bash
mkdir -p /tmp/opencode/yalda && \
curl -sSL 'https://rnicomp.ir/files/9fd61beb8d2c307b9e0146d580fdc229/simorgh_yalda.jpeg?token=<redacted>' \
  -o /tmp/opencode/yalda/simorgh_yalda.jpeg && \
file /tmp/opencode/yalda/simorgh_yalda.jpeg && \
ls -l /tmp/opencode/yalda/simorgh_yalda.jpeg
```

### 2. Inspect file type and EXIF

`file` output:

```text
/tmp/opencode/yalda/simorgh_yalda.jpeg: JPEG image data, JFIF standard 1.01, aspect ratio, density 1x1, segment length 16, Exif Standard: [TIFF image data, big-endian, direntries=3, description=rni{s1m0rgh_y4ld4_m0b4r4k}], baseline, precision 8, 231x300, components 3
-rw-rw-r-- 1 solcoteh solcoteh 30171 Dec 24 10:33 /tmp/opencode/yalda/simorgh_yalda.jpeg
```

The EXIF `ImageDescription` field contained the flag:

```text
rni{s1m0rgh_y4ld4_m0b4r4k}
```

### 3. Alternative inspection commands

```bash
exiftool /tmp/opencode/yalda/simorgh_yalda.jpeg
```

or:

```bash
strings -a /tmp/opencode/yalda/simorgh_yalda.jpeg | grep -i 'rni{'
```

## Key Findings

- The image was a normal JPEG (`231x300`, 30171 bytes) with EXIF metadata.
- The hidden message was stored in the EXIF description.
- Flag: `rni{s1m0rgh_y4ld4_m0b4r4k}`

## Lessons Learned

- Always inspect metadata (`file`, `exiftool`, `strings`) before more complex image analysis.
- EXIF fields like `ImageDescription`, `UserComment`, `Artist`, and `Copyright` are common hiding places for easy CTF flags.
- A normal-looking image can still contain sensitive metadata.

## Defensive Insights

- Strip sensitive metadata from images before publishing.
- Apply metadata-removal policies in media pipelines and user-upload workflows.
- Treat metadata as data exposure, not just file decoration.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [assets/simorgh_yalda.jpeg](assets/simorgh_yalda.jpeg) | The challenge image (copy for quick viewing). |
| [source/original/simorgh_yalda.jpeg](source/original/simorgh_yalda.jpeg) | Original challenge image as downloaded (preserved byte-for-byte). |
| [../source-manifest.tsv](../source-manifest.tsv) | Event-level source inventory with sizes and SHA-256 digests. |

## References

- ExifTool — https://exiftool.org/
- CIPA EXIF standard overview — https://www.cipa.jp/std/documents/e/DC-008-2012_E.pdf

## Original Source

- **Original source:** Event file link on `rnicomp.ir` for challenge "The Simurgh's Hidden Secret on Yalda Night".
- **Original language/context:** Persian challenge prompt.
- **Materials used:** Downloaded `simorgh_yalda.jpeg` and `file`/EXIF inspection output.
- **Editorial note:** The original download URL contained a user-specific token and is redacted. The image itself is preserved unchanged under `source/original/`.

---

[Event README](../README.md) · [Repository README](../../README.md)
