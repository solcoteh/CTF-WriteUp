# فایل‌ها و شناسه‌های قابل بازتولید

| مورد | مقدار |
|---|---|
| آرشیو ورودی | `WhoFramedMontyPython.7z` |
| اندازه آرشیو | 4,990,306 bytes |
| SHA-256 آرشیو | `eb03be87c14bbf7c9573887b5539e287f7f952fac52e5988478788d7f81e5013` |
| فایل استخراج‌شده | `monty` |
| اندازه ELF | 5,081,928 bytes |
| SHA-256 ELF | `bc199b6a4b6645a56b2e51c2c90462c9578a6338b3eb062ea2034c4a9d43dc0d` |
| اندازه main marshal | 1,301 bytes |
| SHA-256 main marshal | `5991d684426aee8054445d3a2b8c6804362a79a2d58556675be1568047ae4493` |
| اندازه PYZ | 627,093 bytes |
| SHA-256 PYZ | `c151abf0f9be8eb90e19bc03bc295ead07dead1b3fa6b3e8df7691de04d41070` |

## مشخصات ELF

- ELF 64-bit, little-endian, x86-64
- Dynamically linked
- Stripped
- Entry point: `0x4024e6`
- بخش PyInstaller در section با نام `pydata` قرار دارد.
- offset شروع CArchive برابر `58068` (`0xe2d4`) است.

## مشخصات 7z

- packed stream: `4,990,160` bytes
- خروجی AES قبل از LZMA2: `4,990,149` bytes
- خروجی نهایی: `5,081,928` bytes
- CRC32 خروجی: `ad421946`
- AES KDF: تعداد دور `2^19`
- روش رمزگذاری: AES-256-CBC
- فشرده‌سازی بعد از رمزگشایی: LZMA2
