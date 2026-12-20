# SmallMac CTF — بسته‌ی گزارش و ابزارها

این بسته شامل گزارش کامل فارسی، اسکریپت‌های بازتولید استخراج و رمزگشایی، فایل ورودی چالش، اپلیکیشن استخراج‌شده و شواهد تحلیل ایستا است.

## نتیجه

```text
DrWeb2024{T1m3_7o_G3t_5w1F7y}
```

## ساختار پوشه‌ها

```text
SmallMac_CTF_Writeup/
├── README.md
├── writeup.md
├── requirements.txt
├── extract_winzip_aes.py
├── solve.py
├── analyze.sh
├── input/
│   └── SmallMac.zip
├── extracted/
│   └── CTF.app/                 # نسخه‌ی استخراج‌شده از ورودی
└── evidence/
    ├── archive_inventory.txt
    ├── metadata.txt
    ├── relevant_strings.txt
    ├── strings_full.txt
    ├── crypto_disassembly.txt
    ├── disassembly_full.txt
    └── hashes.sha256
```

## اجرای سریع

به Python 3.9 یا جدیدتر و پکیج `cryptography` نیاز است.

```bash
python3 -m venv .venv
source .venv/bin/activate          # در Windows: .venv\\Scripts\\activate
python3 -m pip install -r requirements.txt

# استخراج فایل ورودی؛ در صورت حذف --password، رمز به‌صورت مخفی پرسیده می‌شود.
python3 extract_winzip_aes.py input/SmallMac.zip -o recreated_extraction --password drweb

# رمزگشایی هر دو مسیر و چاپ فلگ واقعی
python3 solve.py
```

رمز آرشیو ورودی: `drweb`

برای بازتولید تحلیل ایستا (به ابزارهای `file`، `strings` و `llvm-objdump` نیاز است):

```bash
./analyze.sh
```

`writeup.md` گزارش اصلی و قدم‌به‌قدم است. فایل‌های داخل `evidence/` خروجی‌ها و شواهدی هستند که گزارش بر اساس آن‌ها نوشته شده است.
