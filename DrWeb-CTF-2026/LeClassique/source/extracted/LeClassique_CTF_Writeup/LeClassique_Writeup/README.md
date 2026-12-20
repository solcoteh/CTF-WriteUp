# LeClassique — CTF write-up bundle

این بسته شامل رایتاپ فارسی، اسکریپت‌های بازتولید، آرشیو اولیه، APK استخراج‌شده و شواهد است.

## فایل اصلی

- [`LeClassique_Writeup.md`](LeClassique_Writeup.md): رایتاپ کامل و مرحله‌به‌مرحله.

## شروع سریع

```bash
python3 -m pip install -r requirements.txt

# استخراج APK از آرشیو AES با رمز drweb
python3 scripts/extract_outer_zip.py challenge/LeClassique.zip \
  --password drweb \
  --output /tmp/app-release.apk

# بررسی فایل‌های مهم APK و hashها
python3 scripts/apk_inventory.py /tmp/app-release.apk

# بازتولید رمزگشایی Affine و فلگ
python3 scripts/affine_decode.py

# بررسی رشته‌ها و متدهای مهم DEX
unzip -p /tmp/app-release.apk classes.dex > /tmp/classes.dex
python3 scripts/dex_inspect.py /tmp/classes.dex
```

## ساختار بسته

- `challenge/LeClassique.zip`: آرشیو اصلی ارائه‌شده در چالش.
- `challenge/app-release.apk`: APK استخراج‌شده و hash-verified.
- `evidence/import.lua.bin`: asset خام `assets/import.lua` از APK.
- `evidence/apk_metadata.txt`: اطلاعات manifest، کتابخانه‌ها و SHA-256ها.
- `evidence/dex_inspection.txt`: خروجی اسکریپت بررسی DEX.
- `evidence/recovered_strings.txt`: رشته‌های رمز‌شده/رمزگشایی‌شده استفاده‌شده در حل.
- `evidence/bundle_files.sha256`: hash فایل‌های داخل بسته برای صحت‌سنجی.
- `scripts/extract_outer_zip.py`: استخراج WinZip AES.
- `scripts/apk_inventory.py`: inventory و hash فایل‌های مهم APK.
- `scripts/dex_inspect.py`: استخراج string IDs و متدهای اپ از DEX.
- `scripts/affine_decode.py`: رمزگشایی Affine و بازسازی رمز/فلگ.

## وابستگی‌ها

- Python 3.10+
- `cryptography` برای استخراج WinZip AES
- ابزارهای اختیاری برای تحلیل عمیق‌تر APK: JADX، Apktool، Android SDK Build Tools
