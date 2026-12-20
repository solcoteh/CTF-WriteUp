# فهرست شواهد

این پوشه شامل خروجی ابزارها و ثابت‌های قابل‌بازتولید است.

- `archive_listing.json`: offset، اندازه، flags، salt و CRC اعضای RAR.
- `artifact_manifest.json`: اندازه، CRC32 و SHA-256 artifactها.
- `crypto_constants.json`: ثابت‌های رمزنگاری و نام بازیابی‌شده.
- `pdf_validation.json`: metadata و متن استخراج‌شده از PDF.
- `SHA256SUMS`: hash فایل‌های artifact.
- `disasm_keygen.asm`: تابع ساخت scalar و فراخوانی‌های
  RNG/time/rand/hash.
- `disasm_filename_transform.asm`: PRGA و Base64 سفارشی نام فایل.
- `disasm_x25519.asm`: تابع Curve25519/X25519 و clamp scalar.
- `disasm_md5.asm`: مسیر MD5.
- `disasm_sha512.asm`: مسیر SHA-512.
- `disasm_salsa20_8.asm`: core Salsa20/8.
- `disasm_msvc_rand.asm`: پیاده‌سازی rand/srand سازگار با MSVC.
- `disasm_time_wrapper.asm`: wrapper زمان سیستم.
- فایل‌های `.log`: خروجی‌های ابزارهای `file`, `objdump`, `strings`, PDF و
  اجرای اسکریپت‌ها.

برای تولید دوباره خروجی‌های PE:

``` bash
bash tools/generate_evidence.sh
```
