# بسته تحلیل چالش Dr.Web CTF

این پوشه شامل گزارش فارسی، آرشیو ورودی، فایل‌های واقعاً استخراج‌شده، نمونه
اجرایی برای تحلیل ایستا، payload رمزگذاری‌شده، PDF قابل‌خواندنِ موجود در
گفت‌وگو، کدهای بازتولید مراحل تأییدشده و شواهد disassembly است.

## فلگ

``` text
DrWeb2024{aNy_CryPt0_SchEmE_can_bE_Br0keN_dUe_2_wEAk_keY$,1sn'T_iT?}
```

کاربر صحت این فلگ را تأیید کرده است. مقدار بالا از متن PDF موجود استخراج
می‌شود؛ نام رمزگشایی‌شده PDF فقط سرنخ مرحله قبل است و فلگ نهایی نیست.

## شروع سریع

### پیش‌نیازها

- Python 3.10 یا جدیدتر
- Linux توصیه می‌شود
- کتابخانه سیستمی `libarchive` برای decompress کردن streamهای RAR
- `binutils` و `file` برای بازتولید گزارش PE/disassembly

در Debian/Ubuntu:

``` bash
sudo apt-get update
sudo apt-get install -y libarchive13 binutils file
python3 -m pip install -r requirements.in
```

### اجرای مراحل تأییدشده

``` bash
bash tools/run_confirmed.sh
```

یا مرحله‌به‌مرحله:

``` bash
python3 tools/extract_rar3.py artifacts/Readme.txt.rar \
  --password drweb \
  --out work/reextracted \
  --keep-intermediate

python3 tools/decode_filename.py artifacts/encrypted/Crypt.exe --roundtrip

python3 tools/extract_pdf_flag.py artifacts/derived/DrWeb_recovered.pdf \
  --render-dir work/pdf_pages

python3 tools/verify_artifacts.py .
```

### تولید مجدد شواهد PE

``` bash
bash tools/generate_evidence.sh
```

**هشدار:** `Crypt.exe` به‌صورت ایستا تحلیل شده و در هیچ مرحله‌ای اجرا
نمی‌شود. آن را روی سیستم اصلی اجرا نکنید.

## وضعیت فنی مهم

استخراج آرشیو RAR و بازیابی نام فایل با CRC و round-trip قابل‌بازتولید
هستند. تحلیل ایستای PE مسیر X25519، MD5، SHA-512 و Salsa20/8 را نشان
می‌دهد. با این حال، seed دقیق `time()` و کلید خصوصی موقت در این بسته
بازیابی و با trailer تطبیق داده نشده‌اند.

فایل `DrWeb_recovered.pdf` در بسته، همان PDF قابل‌خواندنی است که پیش‌تر در
گفت‌وگو ارائه شده بود. متن آن فلگ درست را دارد؛ اما اندازه‌اش با اندازه
plaintext مورد انتظار از payload برابر نیست. بنابراین این بسته ادعای
رمزگشایی end-to-end و بایت‌به‌بایت payload به این PDF را مطرح نمی‌کند.
جزئیات در `LIMITATIONS.md` و بخش‌های پایانی `writeup.md` آمده‌اند.

## ساختار پوشه

``` text
DrWeb_CTF_Complete_Writeup/
├── README.md
├── writeup.md
├── LIMITATIONS.md
├── FLAG.md
├── requirements.in
├── artifacts/
│   ├── Readme.txt.rar
│   ├── readme.txt
│   ├── encrypted/
│   │   ├── Crypt.exe
│   │   └── pQo1eyYCrZfv0ndQhPPDSBqLStF39GKaO2RzHPVa-QWkW0==.encrypted
│   ├── derived/
│   │   ├── DrWeb_recovered.pdf
│   │   ├── DrWeb_recovered_normalized.pdf
│   │   └── recovered_page.png
│   └── intermediate/
│       └── rar_with_decrypted_compressed_streams.rar
├── tools/
│   ├── extract_rar3.py
│   ├── decode_filename.py
│   ├── extract_pdf_flag.py
│   ├── verify_artifacts.py
│   ├── probe_seed.py
│   ├── generate_evidence.sh
│   └── run_confirmed.sh
└── evidence/
    ├── archive_listing.json
    ├── artifact_manifest.json
    ├── crypto_constants.json
    ├── pdf_validation.json
    ├── SHA256SUMS
    ├── disassembly files
    └── tool output logs
```

برای گزارش قدم‌به‌قدم، `writeup.md` را بخوانید.
