# Write-up کامل CTF — Unstoppable / Who Framed Monty Python

> **Flag نهایی:** `DrWeb2024{17_W45_th4t_5tup1d_d1ct}`  
> **رمز آرشیو:** `drweb`  
> **فایل داخل آرشیو:** `monty`

این گزارش مسیر حل را از آرشیو رمزدار تا معکوس‌سازی منطق اعتبارسنجی و تأیید فلگ مستند می‌کند. فایل‌های اجرایی و اسکریپت‌های استفاده‌شده نیز در همین بسته قرار دارند.

---

## 0. اطلاعات اولیه چالش

اطلاعاتی که همراه چالش ارائه شده بود:

- عنوان/سرنخ رسانه‌ای: `Unstoppable | Sandaru Sathsara (0:46)`
- نام آرشیو: `WhoFramedMontyPython.7z`
- گذرواژه آرشیو: `drweb`

در این حل، مسیر اصلی از خود آرشیو و فایل اجرایی داخل آن به دست آمد. فایل صوتی/رسانه‌ای جداگانه‌ای در اختیار این تحلیل نبود و برای استخراج فلگ نیز به آن نیاز نشد.

## 1. استخراج آرشیو 7z

### 1.1. استخراج معمول با 7-Zip

اگر 7-Zip روی سیستم نصب باشد، روش ساده این است:

```bash
7z l -pdrweb WhoFramedMontyPython.7z
7z x -pdrweb WhoFramedMontyPython.7z -oextracted
```

پس از استخراج، فایل زیر به دست می‌آید:

```text
extracted/
└── monty
```

### 1.2. استخراج بازتولیدپذیر با اسکریپت همراه

برای اینکه جزئیات رمزگشایی هم قابل بازبینی باشد، اسکریپت `scripts/decrypt_archive.py` داخل بسته قرار داده شده است.

پیش‌نیاز:

```bash
python -m pip install -r requirements.txt
```

اجرا:

```bash
python scripts/decrypt_archive.py \
  original/WhoFramedMontyPython.7z \
  --password drweb \
  --output challenge/monty
```

خروجی مورد انتظار:

```text
[+] password       : drweb
[+] AES cycles     : 2^19
[+] packed size    : 4990160
[+] unpacked size  : 5081928
[+] CRC32          : ad421946
[+] wrote          : challenge/monty
```

### 1.3. نکته فنی درباره رمزگذاری آرشیو

هدر 7z نشان می‌دهد که stream داده با AES رمز شده و پس از رمزگشایی با LZMA2 باز می‌شود. اسکریپت همراه، همین ترتیب را پیاده‌سازی می‌کند:

1. خواندن Next Header و بررسی CRC هدر.
2. خواندن اندازه stream فشرده از PackInfo.
3. خواندن مشخصات AES از Folder/Coder metadata.
4. تبدیل گذرواژه `drweb` به UTF-16LE.
5. مشتق‌سازی کلید با SHA-256 و `2^19` دور.
6. رمزگشایی AES-256-CBC.
7. حذف بایت‌های padding انتهای stream رمزگشایی‌شده با استفاده از اندازه ثبت‌شده در هدر.
8. بازکردن LZMA2.
9. کنترل اندازه خروجی و CRC32.

مقادیر مهم ثبت‌شده:

| مشخصه | مقدار |
|---|---:|
| اندازه stream رمز‌شده | 4,990,160 bytes |
| اندازه خروجی AES / ورودی LZMA2 | 4,990,149 bytes |
| اندازه فایل نهایی | 5,081,928 bytes |
| CRC32 فایل نهایی | `ad421946` |

برابری CRC32 و اندازه خروجی، تأیید می‌کند که استخراج با گذرواژه درست انجام شده است.

---

## 2. شناسایی فایل `monty`

ابتدا نوع فایل را بررسی می‌کنیم:

```bash
file challenge/monty
```

خروجی:

```text
ELF 64-bit LSB executable, x86-64, dynamically linked,
interpreter /lib64/ld-linux-x86-64.so.2, stripped
```

پس فایل، یک executable لینوکسی 64 بیتی است؛ نه فایل متنی و نه اسکریپت Python معمولی.

برای بررسی بیشتر:

```bash
readelf -h challenge/monty
readelf -S challenge/monty
strings -a challenge/monty | grep -Ei 'python|pyinstaller|PYZ|libpython'
```

نکته‌های مهم:

- معماری: `x86-64`
- نوع ELF: `EXEC`
- فایل stripped است.
- یک section با نام `pydata` وجود دارد.
- رشته‌هایی مانند `PYZ-00.pyz` و `libpython3.8.so.1.0` در باینری دیده می‌شوند.
- امضای PyInstaller در انتهای داده‌های باینری قابل پیدا کردن است.

این نشانه‌ها می‌گویند که فایل، یک برنامه Python است که با PyInstaller به executable تبدیل شده است.

---

## 3. استخراج محتوای PyInstaller

### 3.1. پیدا کردن CArchive cookie

امضای CArchive در PyInstaller این بایت‌هاست:

```python
b"MEI\x0c\x0b\x0a\x0b\x0e"
```

با جست‌وجوی این امضا در باینری، cookie در offset زیر پیدا شد:

```text
5079797
```

ساختار cookie شامل این فیلدهاست:

| فیلد | مقدار |
|---|---:|
| `pkg_length` | 5,021,817 |
| `toc_offset` | 5,020,065 |
| `toc_length` | 1,664 |
| `pyvers` | 308 |
| Python library | `libpython3.8.so.1.0` |
| شروع CArchive | 58,068 |

کد نسخه `308` نشان‌دهنده Python 3.8 است. نام کتابخانه تعبیه‌شده نیز `libpython3.8.so.1.0` است.

### 3.2. استخراج TOC و فایل‌ها

اسکریپت `scripts/extract_pyinstaller.py` ساختار CArchive را می‌خواند:

```bash
python scripts/extract_pyinstaller.py \
  challenge/monty \
  --output artifacts/pyinstaller_extracted
```

این اسکریپت:

1. cookie را پیدا می‌کند.
2. اندازه package و محل TOC را می‌خواند.
3. رکوردهای TOC را یکی‌یکی parse می‌کند.
4. داده‌های فشرده‌شده را با zlib باز می‌کند.
5. فایل‌ها را با نام و مسیر اصلی‌شان استخراج می‌کند.

مهم‌ترین ورودی‌های TOC:

| نام | Offset | Packed | Unpacked | نوع |
|---|---:|---:|---:|:---:|
| `monty` | 14,529 | 956 | 1,301 | `s` |
| `pyiboot02_builtins` | 13,324 | 1,205 | 1,776 | `s` |
| `base_library.zip` | 4,162,811 | 230,161 | 843,887 | `x` |
| `PYZ-00.pyz` | 4,392,972 | 627,093 | 627,093 | `z` |
| `libpython3.8.so.1.0` | 2,030,791 | 2,076,050 | 5,449,112 | `b` |

فهرست کامل TOC در فایل `analysis/carchive_toc.md` قرار دارد.

### 3.3. چرا فایل `monty` را نمی‌توان مستقیماً با Python جدید باز کرد؟

ورودی `monty` یک code object سریال‌شده با `marshal` پایتون 3.8 است؛ فایل source با پسوند `.py` نیست.

به همین دلیل اجرای مستقیم `marshal.loads()` با Python نسخه‌های جدیدتر ممکن است با خطای `bad marshal data` مواجه شود. برای تحلیل دقیق باید از runtime سازگار با Python 3.8 استفاده کرد.

در این بسته فایل خام آن با نام زیر نگه‌داری شده است:

```text
artifacts/monty.marshal
```

همچنین `scripts/dump_marshal38.c` یک ابزار اختیاری برای خواندن metadata و bytecode همین marshal با `libpython3.8.so.1.0` تعبیه‌شده در PyInstaller است.

---

## 4. تحلیل توابع Python

با بررسی code object اصلی، دو تابع مهم دیده می‌شود:

- `blocks`
- `validate`

همچنین چند مقدار عددی در سطح ماژول تعریف شده‌اند.

### 4.1. تابع `blocks`

منطق بازسازی‌شده تابع به شکل زیر است:

```python
def blocks(s, length):
    pad = (length - len(s) % length) % length
    s += chr(pad) * pad

    for i in range(0, len(s), length):
        yield s[i:i + length]
```

کار تابع:

1. طول ورودی را می‌گیرد.
2. آن را به بلوک‌های ۸ کاراکتری تقسیم می‌کند.
3. اگر طول مضرب ۸ نباشد، padding اضافه می‌کند.
4. مقدار padding برابر تعداد بایت‌های padding است؛ مشابه روش PKCS#7.

برای فلگ نهایی:

```text
DrWeb2024{17_W45_th4t_5tup1d_d1ct}
```

طول رشته ۳۴ کاراکتر است. بنابراین برای رسیدن به ۴۰ کاراکتر، شش بایت `\x06` اضافه می‌شود.

بلوک‌ها:

```text
1. DrWeb202
2. 4{17_W45
3. _th4t_5t
4. up1d_d1c
5. t}\x06\x06\x06\x06\x06\x06
```

در مجموع پنج بلوک ۸ بایتی داریم.

### 4.2. ثابت‌های تابع اعتبارسنجی

دو آرایه مهم از code object استخراج شدند.

آرایه `T`:

```python
T = [
    144323128778537246264777,
    110659241038466537352599,
    201272379867681649699817,
    247624349675709870348059,
    245621479647718685476093,
]
```

آرایه `R`:

```python
R = [
    828385882606,
    1032849381450930,
    1405689420768219826,
    154991326850610,
    9576329706570,
]
```

برای هر بلوک، یک عدد بزرگ از بایت‌های آن ساخته می‌شود:

```python
a = int.from_bytes(block.encode(), "big")
```

سپس مقدار زیر محاسبه می‌شود:

```python
m = ((a + 17) * 29262) ^ 4529
```

علامت `^` در Python عملگر XOR بیتی است، نه توان.

شرط اصلی اعتبارسنجی پس از ساده‌سازی چنین است:

```python
T[i] % m == R[i]
```

یعنی باقی‌مانده تقسیم مقدار متناظر از آرایه `T` بر `m` باید با مقدار متناظر از آرایه `R` برابر باشد.

---

## 5. لایه مبهم‌سازی PyInstaller و متغیر `tt`

این قسمت مهم‌ترین تله تحلیل است.

در CArchive فایلی با نام `pyiboot02_builtins` وجود دارد. این فایل یک runtime hook است که پیش از اجرای اسکریپت اصلی اجرا می‌شود.

داخل آن، یک blob فشرده وجود دارد که پس از بازکردن، map زیر را می‌دهد:

```python
{
    "hh": compile("k - 1299438726123", "", "eval"),
    "jj": compile("0x15a2bff5 << 32", "", "eval"),
    "vv": compile("__import__('math').sqrt", "", "eval"),
    "ff": compile(
        "iter([l + 21938543607537, "
        "777142040687048661846 // n, "
        "0x85909993 | jj, "
        "211028864817193 << hh, "
        "int(vv(153020020278169939495309921))])",
        "", "eval"
    ),
    "gg": compile("next(ff)", "", "eval"),
    "tt": compile(
        "(((t + 8236) // gg) * gg + ((t + 8236) % gg))",
        "", "eval"
    ),
}
```

نسخه کامل این map در `analysis/builtins_hook_expressions.txt` قرار دارد.

### 5.1. این map چگونه استفاده می‌شود؟

runtime hook یک subclass از `dict` می‌سازد و با استفاده از `ctypes` دیکشنری builtins ماژول Python را به ساختار سفارشی تغییر می‌دهد.

متد `__missing__` این دیکشنری، code object مربوط به نام موردنظر را در context تابع فراخواننده `eval` می‌کند. به این ترتیب، نام‌هایی مانند `tt` به صورت lazy و در context متغیرهای محلی تابع اعتبارسنجی محاسبه می‌شوند.

پس `tt` واقعاً در runtime قابل resolve شدن است.

**نکته اصلاحی:** برداشت اولیه‌ای که `tt` را متغیر تعریف‌نشده فرض می‌کرد، کامل نبود. تعریف آن در runtime hook پنهان شده است؛ به همین دلیل بررسی جداگانه تابع `validate` بدون اجرای hook می‌تواند به `NameError` برسد، اما اجرای برنامه بسته‌بندی‌شده این لایه را هم اجرا می‌کند.

### 5.2. ساده‌سازی عبارت `tt`

عبارت مخفی:

```python
((x // gg) * gg) + (x % gg)
```

طبق رابطه تقسیم اقلیدسی، برای `gg` مثبت برابر خود `x` است:

```text
x = (x // gg) * gg + (x % gg)
```

در این چالش:

```python
x = t + 8236
```

تابع `validate` پیش از بررسی، مقدار محلی `t` را ۸۲۳۶ واحد کاهش می‌دهد. بنابراین عبارت `tt` مقدار اولیه `T[i]` را دوباره بازسازی می‌کند.

در نتیجه، شرط پیچیده‌شده:

```python
tt % m == r
```

به شرط ساده زیر تبدیل می‌شود:

```python
T[i] % m == R[i]
```

بقیه عبارت‌های `hh`, `jj`, `vv`, `ff`, `gg` برای مبهم‌سازی مسیر محاسبه استفاده شده‌اند؛ اما پس از ساده‌سازی رابطه تقسیم و باقی‌مانده، نیازی به بازسازی تک‌تک آن‌ها برای حل جبری بلوک‌ها نداریم.

---

## 6. معکوس‌سازی محاسبات و بازیابی هر بلوک

فرمول اصلی:

```python
m = ((a + 17) * 29262) ^ 4529
```

و شرط اعتبارسنجی:

```python
T % m == R
```

برای تعیین خارج‌قسمت، از این واقعیت استفاده می‌کنیم که هر بلوک ۸ بایت ASCII است و بایت اول آن printable است. بنابراین عدد بلوک حداقل به اندازه عدد متناظر با هشت فاصله است و `m` حداقل حدود `6.77 × 10^22` خواهد بود. با توجه به بزرگ‌ترین مقدار `T`، خارج‌قسمت `q = T // m` حداکثر ۳ است.

پس فقط `q = 1, 2, 3` را بررسی می‌کنیم. برای هر مقدار:

```text
T = q * m + R
m = (T - R) // q
```

سپس فرمول را معکوس می‌کنیم و فقط بلوکی را می‌پذیریم که:
- تقسیم معکوس بر ۲۹۲۶۲ بدون باقی‌مانده باشد؛
- در ۸ بایت جا شود؛
- از کاراکترهای ASCII قابل‌چاپ و padding مجاز تشکیل شده باشد؛
- شرط اصلی `T % m == R` را نیز پاس کند.

در هر پنج موقعیت فقط یک جواب معتبر پیدا می‌شود و در همه آن‌ها `q = 1` است؛ بنابراین در جواب نهایی `m = T - R` خواهد بود.

حالا فرمول را معکوس می‌کنیم.

ابتدا XOR را برمی‌گردانیم:

```python
m ^ 4529 = (a + 17) * 29262
```

سپس تقسیم بر ۲۹۲۶۲:

```python
a = ((m ^ 4529) // 29262) - 17
```

و چون هر بلوک دقیقاً ۸ بایت است:

```python
block = a.to_bytes(8, "big")
```

این عملیات برای هر پنج جفت `T[i]` و `R[i]` انجام می‌شود.

### 6.1. نتیجه محاسبات

| شماره | بلوک بازیابی‌شده |
|---:|---|
| 1 | `DrWeb202` |
| 2 | `4{17_W45` |
| 3 | `_th4t_5t` |
| 4 | `up1d_d1c` |
| 5 | `t}` به‌همراه شش بایت `\x06` |

جدول کامل مقادیر `T`، `R`، `m` و عدد صحیح بازیابی‌شده در `analysis/flag_calculation.md` موجود است.

### 6.2. حذف padding و چسباندن بلوک‌ها

پس از چسباندن پنج بلوک، شش بایت `\x06` انتهای رشته حذف می‌شوند.

```python
raw = b"".join(recovered_blocks)
pad = raw[-1]
flag_bytes = raw[:-pad]
flag = flag_bytes.decode("ascii")
```

رشته حاصل:

```text
DrWeb2024{17_W45_th4t_5tup1d_d1ct}
```

---

## 7. کد حل مستقل

اسکریپت کامل حل جبری در این مسیر قرار دارد:

```text
scripts/solve.py
```

اجرا:

```bash
python scripts/solve.py
```

این اسکریپت:

1. مقادیر `T` و `R` را تعریف می‌کند.
2. برای هر بلوک `m = T - R` را محاسبه می‌کند.
3. XOR را معکوس می‌کند.
4. تقسیم دقیق بر ۲۹۲۶۲ را بررسی می‌کند.
5. عدد را به ۸ بایت big-endian تبدیل می‌کند.
6. padding را بررسی و حذف می‌کند.
7. فلگ نهایی را چاپ می‌کند.

نسخه خوانا و ساده‌شده تابع اعتبارسنجی نیز در فایل زیر است:

```text
scripts/reconstructed_validator.py
```

این فایل وابسته به PyInstaller یا marshal نیست و منطق نهایی اعتبارسنجی را مستقل پیاده‌سازی می‌کند:

```bash
printf '%s\n' 'DrWeb2024{17_W45_th4t_5tup1d_d1ct}' \
  | python scripts/reconstructed_validator.py
```

خروجی:

```text
Flag: Correct!
```

---

## 8. تأیید با باینری اصلی

برای اطمینان، فلگ بازیابی‌شده به خود فایل ELF اصلی داده شد.

دستور:

```bash
chmod +x challenge/monty
printf '%s\n' 'DrWeb2024{17_W45_th4t_5tup1d_d1ct}' | ./challenge/monty
```

خروجی:

```text
Monty said he didn't write this program, despite some parts of its code look seemingly familiar...
Help detective Dreddy Webiant to figure out who framed Monty Python.
Your clue: Thanks god you uncovered the mystery!
DrWeb2024{17_W45_th4t_5tup1d_d1ct}
```

همچنین اسکریپت زیر این تست را خودکار انجام می‌دهد:

```bash
python scripts/verify_binary.py challenge/monty
```

> **هشدار اجرایی:** فایل ELF از آرشیو challenge استخراج شده و یک فایل اجرایی ناشناس محسوب می‌شود. اگر می‌خواهید آن را اجرا کنید، این کار را در VM یا محیط ایزوله انجام دهید، نه روی سیستم اصلی حاوی اطلاعات حساس.

---

## 9. معنی عبارت داخل فلگ

بدنه فلگ به صورت Leetspeak نوشته شده است:

```text
17_W45_th4t_5tup1d_d1ct
```

خوانش آن:

```text
it_was_that_stupid_dict
```

تبدیل‌های اصلی:

- `1` → `i`
- `7` → `t`
- `4` → `a`
- `5` → `s`

این عبارت با تله اصلی چالش، یعنی دیکشنری builtins سفارشی و مبهم‌سازی مبتنی بر آن، ارتباط دارد.

---

## 10. ساختار فایل‌های تحویلی

```text
WhoFramedMontyPython_Writeup/
├── README.md
├── requirements.txt
├── original/
│   └── WhoFramedMontyPython.7z
├── challenge/
│   └── monty
├── scripts/
│   ├── decrypt_archive.py
│   ├── extract_pyinstaller.py
│   ├── solve.py
│   ├── reconstructed_validator.py
│   ├── verify_binary.py
│   └── dump_marshal38.c
├── analysis/
│   ├── metadata.md
│   ├── carchive_toc.md
│   ├── builtins_hook_expressions.txt
│   └── flag_calculation.md
└── artifacts/
    ├── monty.marshal
    ├── PYZ-00.pyz
    ├── pyiboot02_builtins.marshal
    └── pyinstaller_extracted/
        ├── monty
        ├── pyiboot02_builtins
        ├── pyimod01_archive
        ├── pyimod02_importers
        ├── pyimod03_ctypes
        ├── base_library.zip
        ├── PYZ-00.pyz
        ├── libpython3.8.so.1.0
        └── سایر فایل‌ها و کتابخانه‌های همراه PyInstaller
```

### شرح فایل‌ها

| فایل | کاربرد |
|---|---|
| `original/WhoFramedMontyPython.7z` | آرشیو ورودی اصلی |
| `challenge/monty` | فایل ELF استخراج‌شده |
| `scripts/decrypt_archive.py` | رمزگشایی آرشیو 7z با AES و بازکردن LZMA2 |
| `scripts/extract_pyinstaller.py` | استخراج CArchive و TOC از باینری PyInstaller |
| `scripts/solve.py` | معکوس‌سازی فرمول و بازیابی فلگ |
| `scripts/reconstructed_validator.py` | نسخه ساده و خوانای منطق اعتبارسنجی |
| `scripts/verify_binary.py` | اجرای باینری اصلی و بررسی پذیرش فلگ |
| `scripts/dump_marshal38.c` | سورس ابزار اختیاری بررسی marshal با Python 3.8 تعبیه‌شده |
| `artifacts/monty.marshal` | code object خام اسکریپت اصلی |
| `artifacts/PYZ-00.pyz` | آرشیو ماژول‌های Python در PyInstaller |
| `artifacts/pyiboot02_builtins.marshal` | runtime hook حاوی مبهم‌سازی builtins |
| `analysis/carchive_toc.md` | فهرست کامل ورودی‌های CArchive |
| `analysis/builtins_hook_expressions.txt` | عبارت‌های پنهان‌شده در runtime hook |
| `analysis/flag_calculation.md` | محاسبات عددی هر بلوک |
| `analysis/metadata.md` | اندازه‌ها، نسخه‌ها، CRC و SHA-256 فایل‌ها |

---

## 11. اجرای کامل از ابتدا

اگر بخواهید کل مسیر را از آرشیو اصلی بازتولید کنید:

```bash
# 1) نصب وابستگی
python -m pip install -r requirements.txt

# 2) رمزگشایی آرشیو و استخراج ELF
python scripts/decrypt_archive.py \
  original/WhoFramedMontyPython.7z \
  -p drweb \
  -o challenge/monty

# 3) استخراج فایل‌های PyInstaller
python scripts/extract_pyinstaller.py \
  challenge/monty \
  -o artifacts/pyinstaller_extracted

# 4) حل جبری و بازیابی فلگ
python scripts/solve.py

# 5) تست نسخه بازسازی‌شده validator
printf '%s\n' 'DrWeb2024{17_W45_th4t_5tup1d_d1ct}' \
  | python scripts/reconstructed_validator.py

# 6) تأیید با باینری اصلی (در محیط ایزوله)
python scripts/verify_binary.py challenge/monty
```

---

## 12. جمع‌بندی تکنیک‌های استفاده‌شده

در این چالش چند تکنیک مهم Reverse Engineering و تحلیل Python به کار رفت:

1. استخراج آرشیو 7z رمزدار.
2. شناسایی نوع فایل با `file` و `readelf`.
3. تشخیص PyInstaller از روی CArchive cookie و رشته‌های داخلی.
4. استخراج TOC و فایل‌های داخلی PyInstaller.
5. تشخیص نسخه Python از روی `libpython3.8.so.1.0` و cookie.
6. تحلیل marshal code object به جای source code.
7. بررسی runtime hook و دیکشنری builtins سفارشی.
8. ساده‌سازی رابطه تقسیم و باقی‌مانده.
9. معکوس‌سازی XOR و ضرب با حساب صحیح.
10. بازیابی بلوک‌های ۸ بایتی و حذف padding.
11. تأیید فلگ با validator بازسازی‌شده و executable اصلی.

## Flag نهایی

```text
DrWeb2024{17_W45_th4t_5tup1d_d1ct}
```
