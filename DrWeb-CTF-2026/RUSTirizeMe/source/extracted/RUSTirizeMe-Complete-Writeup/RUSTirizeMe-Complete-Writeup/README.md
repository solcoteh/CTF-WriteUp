# RUSTirizeMe --- بسته رایتاپ و ابزارها

این بسته شامل رایتاپ فارسی، اسکریپت‌های Python و Evidence استخراج‌شده از
نمونه `not_a_stealer.exe` است.

## شروع سریع

1.  نمونه اصلی را در `input/not_a_stealer.exe` قرار دهید.
2.  Python 3.9 یا جدیدتر نصب باشد.
3.  از ریشه پروژه دستورات زیر را اجرا کنید:

``` bash
python scripts/analyze_pe.py input/not_a_stealer.exe
python scripts/extract_strings.py input/not_a_stealer.exe --out evidence
python scripts/recover_flag.py input/not_a_stealer.exe
python scripts/verify_hashes.py input/not_a_stealer.exe
```

در Linux/macOS می‌توانید از این دستور هم استفاده کنید:

``` bash
bash run_all.sh input/not_a_stealer.exe
```

## ساختار

``` text
RUSTirizeMe-Complete-Writeup/
├── writeup.md
├── README.md
├── requirements.txt
├── run_all.sh
├── input/
│   └── README.txt
├── scripts/
│   ├── analyze_pe.py
│   ├── extract_strings.py
│   ├── recover_flag.py
│   └── verify_hashes.py
└── evidence/
    ├── sample_metadata.txt
    ├── pe_analysis.txt
    ├── imports.txt
    ├── strings_ascii.txt
    ├── strings_utf16le.txt
    ├── strings_focus.txt
    ├── md5_hashes.txt
    ├── flag_recovery.txt
    ├── verify_hashes.txt
    ├── disassembly_flag.txt
    ├── disassembly_iocs.txt
    └── decoded_constants.txt
```

## وابستگی‌ها

اسکریپت‌ها فقط از کتابخانه استاندارد Python استفاده می‌کنند. برای بازتولید
disassembly به GNU `objdump` و برای دستورهای `file` و `strings` به
ابزارهای رایج binutils نیاز دارید؛ این ابزارها برای اجرای اسکریپت
بازیابی فلگ ضروری نیستند.

## نکته ایمنی

نمونه اجرا نشده است و فایل EXE اصلی عمداً در ZIP قرار داده نشده است.
تحلیل این چالش با روش Static انجام می‌شود؛ نمونه را روی سیستم اصلی اجرا
نکنید.
