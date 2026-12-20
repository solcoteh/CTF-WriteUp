# Write-up کامل CTF — EverlastingReverse

> **نتیجه نهایی:** `DrWeb2024{Pr4153_7h3_50uRc3_c0D3}`  
> **گذرواژه RAR:** `drweb`  
> **موتور بازی:** Godot 4.3.0  
> **روش نهایی رمزگشایی:** ChaCha20 مطابق RFC 7539 / IETF، با Counter برابر 1 و 20 دور

این گزارش بر اساس فایل واقعی `EverlastingReverse.rar` تهیه شده است. در پوشه `artifacts/` فایل‌های استخراج‌شده‌ی اصلی، در `project_recovered/` منابع بازیابی‌شده از PCK و اسکریپت‌های GDScript decompile‌شده قرار دارند. تمام اسکریپت‌های کمکی لازم نیز در `tools/` هستند.

---

## 1. خلاصه مسیر حل

زنجیره‌ی حل به این صورت است:

1. باز کردن RAR با گذرواژه‌ی `drweb`.
2. شناسایی دو فایل `game.exe` و `game.pck`.
3. تشخیص PCK نسخه‌ی 2 مربوط به Godot 4.3.0 و فعال بودن رمزگذاری Directory آن.
4. بازکردن لودر PE؛ کد آغازین EXE از الگوریتم فشرده‌سازی NRV2E با bit-buffer از نوع LE32 استفاده می‌کند.
5. بازیابی کلید AES-256 مورد استفاده برای Directory فایل PCK با بررسی known-plaintext (`res://`).
6. رمزگشایی Directory با AES-256-CFB و استخراج 88 فایل؛ MD5 تمام فایل‌ها با مقادیر Directory تطبیق داده شد.
7. بازیابی اسکریپت‌های `main.gdc` و `NCrypt/Cipher/CHACHA.gdc` از قالب GDSC/Zstandard.
8. ساخت Key و Nonce از نام Nodeهای صحنه.
9. رمزگشایی رشته‌ی Hex با ChaCha20 و استخراج Flag.

---

## 2. مرحله اول — باز کردن RAR

فایل ورودی:

```text
EverlastingReverse.rar
```

گذرواژه طبق صورت چالش:

```text
drweb
```

با 7-Zip:

```bash
7z x EverlastingReverse.rar -oextracted -pdrweb -y
```

محتوای آرشیو دو فایل است:

| فایل | اندازه |
|---|---:|
| `game.exe` | 17,794,560 bytes |
| `game.pck` | 848,256 bytes |

در این مرحله هنوز Flag به‌صورت مستقیم پیدا نمی‌شود؛ فایل PCK منابع و اسکریپت‌های بازی را در خود دارد.

### Hash فایل‌های ورودی/استخراج‌شده

```text
EverlastingReverse.rar
SHA256: fc41893c233ec7fcbc18face737e21b85350718322fb6b44f1e43bfd8cd07582

 game.exe
SHA256: e65b10ce6befafad51168564cdec047cd4e0c73cfa4d98328cea75be17e1ac04

 game.pck
SHA256: 20c57308074a3490240fba6a43ff5787c25132456500a9fead9325146a3d7b9c
```

نسخه‌ی فایل‌ها در ZIP در مسیر `artifacts/` قرار دارد. نسخه‌ی RAR اصلی هم برای بازتولید مستقل در `original/` قرار داده شده است.

---

## 3. مرحله دوم — شناسایی PCK و نسخه Godot

ابتدای `game.pck` با Magic زیر شروع می‌شود:

```text
47 44 50 43  =  "GDPC"
```

Header فایل PCK این اطلاعات را نشان می‌دهد:

| فیلد | مقدار |
|---|---|
| PCK format version | `2` |
| Godot major | `4` |
| Godot minor | `3` |
| Godot patch | `0` |
| Flags | `0x00000001` |
| File base | `0x1fb0` = `8112` |
| تعداد فایل‌ها | `88` |
| طول Directory رمز‌شده | `0x1f18` = `7960` bytes |
| MD5 ذخیره‌شده‌ی Directory | `45dc9a53fd08926f64b10e3d244b3948` |
| IV مربوط به Directory | `66229c5a425d3380f96ec1e88a82b4b4` |

Flag شماره‌ی 1 در Header به معنی **Encrypted Directory** است. به همین دلیل، پس از File Count به‌جای نام فایل‌ها داده‌ی تصادفی‌مانند دیده می‌شود.

ساختار Blob رمز‌شده در این نسخه به شکل زیر است:

```text
file_count (u32)
MD5 (16 bytes)
plaintext_directory_length (u64)
IV (16 bytes)
AES-256-CFB ciphertext (padded to 16-byte boundary)
```

در این نمونه، `file_count` برابر 88 است و Blob رمز‌شده از Offset `0x64` آغاز می‌شود.

---

## 4. مرحله سوم — بازکردن لودر و بازیابی Key مربوط به PCK

### 4.1 چرا EXE را باید باز کرد؟

فایل `game.exe` یک PE معمولیِ بدون بسته‌بندی نیست. جدول Sectionها یک ناحیه‌ی مجازی بزرگ با `raw size = 0` و یک ناحیه‌ی packed نشان می‌دهد. Entry stub در انتهای ناحیه‌ی packed قرار دارد و منطق آن با Decoder خانواده‌ی UCL/UPX از نوع **NRV2E با bit-buffer نوع LE32** مطابقت دارد.

برای این نمونه:

- ورودی فشرده از File Offset `0x21d` شروع می‌شود.
- مقصد Decompression در RVA برابر `0x1000` است.
- قبل از خروجی، 0x200 بایت PE Header در حافظه Map می‌شود و فاصله تا RVA 0x1000 با صفر پر می‌شود.
- Decoder با End Marker داخلی NRV2E متوقف می‌شود.

اسکریپت بازتولید این مرحله:

```bash
python3 tools/unpack_nrv2e.py artifacts/game.exe work/unpacked.bin
```

خروجی بررسی‌شده:

```text
source offset : 0x21d
bytes consumed: 17,781,240
output bytes  : 65,082,737
output sha256 : 3dc9f4baaef7f8b48000ca971ca629d553629015b0691d1038690a3e9a34650a
```

فایل بزرگ `unpacked.bin` عمداً داخل ZIP قرار داده نشده؛ با اجرای اسکریپت بالا از روی `game.exe` دوباره ساخته می‌شود.

### 4.2 بازیابی AES Key با Known-Plaintext

پس از بازکردن لودر، داده‌های تصویر حافظه را برای پنجره‌های 32 بایتی بررسی می‌کنیم. برای هر پنجره، آن را به‌عنوان AES-256 key آزمایش می‌کنیم.

در AES-CFB، اولین بلاک Plaintext از رابطه‌ی زیر به دست می‌آید:

```text
P0 = C0 XOR AES-256-Encrypt(Key, IV)
```

ابتدای Directory رمزگشایی‌شده باید شامل این ساختار باشد:

```text
58 00 00 00 72 65 73 3a 2f 2f 2e 67 6f 64 6f 74
|-----------|  r  e  s  :  /  /  .  g  o  d  o  t
    88
```

یعنی طول نام اولین مسیر 88 بایت است و متن مسیر با `res://` شروع می‌شود. اسکنر C موجود در `tools/scan_pck_key.c` همین شرط را بررسی می‌کند.

کامپایل و اجرا:

```bash
gcc -O3 -Wno-deprecated-declarations tools/scan_pck_key.c -lcrypto -o work/scan_pck_key
work/scan_pck_key work/unpacked.bin artifacts/game.pck
```

خروجی:

```text
HIT offset=0x3ad6d50 len=88
key=ecbb01ac54f2cdf7eb22c2c9545c3c8a061b5ac049a8d8e1634293f84431d7fd
first_plain=580000007265733a2f2f2e676f646f74
```

بنابراین کلید AES-256 مورد استفاده برای Directory این است:

```text
ecbb01ac54f2cdf7eb22c2c9545c3c8a061b5ac049a8d8e1634293f84431d7fd
```

**توجه:** این کلید، کلید AES برای بازکردن PCK است؛ با کلید ChaCha20 مرحله‌ی نهایی فرق دارد.

---

## 5. مرحله چهارم — رمزگشایی Directory و استخراج منابع PCK

با AES-256-CFB و IV موجود در Header، Directory را رمزگشایی می‌کنیم. پس از رمزگشایی، MD5 محاسبه‌شده باید با MD5 ذخیره‌شده در Header برابر باشد:

```text
stored MD5 : 45dc9a53fd08926f64b10e3d244b3948
actual MD5 : 45dc9a53fd08926f64b10e3d244b3948
MATCH      : True
```

ساختار هر Entry در Directory:

```text
path_length : u32
path        : UTF-8 bytes (padded to 4-byte alignment)
offset      : u64
size        : u64
md5         : 16 bytes
flags       : u32
```

آدرس واقعی داده‌ی هر فایل از رابطه‌ی زیر به دست می‌آید:

```text
absolute_offset = file_base + entry.offset
```

که در این چالش `file_base = 0x1fb0` است.

اسکریپت استخراج:

```bash
python3 tools/decrypt_pck.py artifacts/game.pck project_recovered
```

نتیجه:

```text
Extracted 88/88 files
Directory MD5 = 45dc9a53fd08926f64b10e3d244b3948
```

اسکریپت علاوه بر Directory MD5، MD5 تک‌تک فایل‌ها را نیز بررسی می‌کند. تمام 88 فایل بدون خطا استخراج شدند. ساختار کامل پروژه در `project_recovered/` قرار دارد.

فایل‌های مهم برای حل:

```text
project_recovered/main.gdc
project_recovered/NCrypt/Cipher/CHACHA.gdc
project_recovered/project.binary
```

---

## 6. مرحله پنجم — بازیابی GDScript از GDSC

فایل‌های `.gdc` در این پروژه با Magic زیر شروع می‌شوند:

```text
GDSC
```

Header اسکریپت اصلی:

```text
GDSC
Tokenizer version: 100
Uncompressed size: 0x8d8c = 36,236 bytes
Compression: Zstandard
```

بنابراین فایل `.gdc` یک فایل متنی معمولی نیست. ابتدا Payload با Zstandard باز می‌شود و سپس Tokenizer Buffer شامل این بخش‌هاست:

- جدول Identifierها
- جدول Constantها از نوع Godot Variant
- Line/Column map
- Token stream

در جدول Identifierها رشته‌ها به‌صورت UTF-32LE و با XOR ثابت `0xB6` ذخیره شده‌اند. اسکریپت `tools/decompile_gdsc.py` این ساختار را می‌خواند و خروجی قابل‌خواندن GDScript می‌سازد.

اجرا:

```bash
python3 tools/decompile_gdsc.py project_recovered
```

فایل‌های `.gd` در کنار فایل‌های `.gdc` ساخته می‌شوند. به دلیل اینکه GDSC توکن‌ها را نگه می‌دارد و نه متن اصلی را، فاصله‌گذاری و Commentهای اصلی عیناً قابل‌بازیابی نیستند؛ اما Identifierها، Constantها و ترتیب Tokenها بازیابی می‌شوند. نسخه‌ی بازسازی‌شده‌ی اسکریپت‌ها در ZIP قرار دارد.

---

## 7. مرحله ششم — استخراج Key و Nonce از main.gd

در `main.gdc` رشته‌ی رمز‌شده‌ی Flag و منطق ساخت Key/Nonce دیده می‌شود. مقدار Ciphertext:

```text
87c4bfe9734d256763a652158db975914b9be5421d5ae069e58a5ceb4cabccbda8
```

بخش اصلی منطق اسکریپت پس از بازسازی به این شکل است:

```gdscript
var k = (
    female_pose_1.name.substr(4, 4)
    + female_pose_2.name.substr(3, 5)
    + "_"
    + spider_sprite.name
    + female_pose_3.name.substr(3, 9)
    + game_over.get_parent().name.substr(5, 7)
)

var v = bg_2.name.substr(2, 5) + "_" + spider_sprite.name
var d = ChaCha.decrypt_hex(flag_enc, k.to_ascii_buffer(), v.to_ascii_buffer())
flag = d.get_string_from_ascii()
```

### 7.1 Nodeهایی که در Key استفاده می‌شوند

مسیرهای Node در اسکریپت اصلی:

| متغیر | مسیر Node | نام Node | عملیات |
|---|---|---|---|
| `female_pose_1` | `whole_screen/right_screen/fem_base` | `fem_base` | `substr(4, 4)` → `base` |
| `female_pose_2` | `whole_screen/right_screen/fem_cool` | `fem_cool` | `substr(3, 5)` → `_cool` |
| `spider_sprite` | `whole_screen/right_screen/spider` | `spider` | نام کامل |
| `female_pose_3` | `whole_screen/right_screen/fem_thinking` | `fem_thinking` | `substr(3, 9)` → `_thinking` |
| `game_over.get_parent()` | والد Label با نام `whole_screen` | `whole_screen` | `substr(5, 7)` → `_screen` |

ترکیب قطعات:

```text
"base" + "_cool" + "_" + "spider" + "_thinking" + "_screen"
```

در نتیجه:

```text
k = base_cool_spider_thinking_screen
```

طول Key برابر 32 بایت ASCII است؛ این دقیقاً طول مورد نیاز برای ChaCha20 با Key 256-bit است.

### 7.2 Nodeهایی که در Nonce استفاده می‌شوند

در اسکریپت:

```gdscript
var v = bg_2.name.substr(2, 5) + "_" + spider_sprite.name
```

و مسیر Node پس‌زمینه:

```text
whole_screen/Panel/BgBlack
```

پس:

```text
bg_2.name = BgBlack
BgBlack.substr(2, 5) = Black
spider_sprite.name = spider
```

در نتیجه:

```text
v = Black_spider
```

طول Nonce برابر 12 بایت ASCII است.

---

## 8. مرحله هفتم — تنظیمات ChaCha20

در `NCrypt/Cipher/CHACHA.gdc` تابع زیر تعریف شده است:

```gdscript
static func decrypt_hex(
    a_in: String,
    a_ky: PackedByteArray,
    a_iv: PackedByteArray,
    a_ctr: int = 1,
    a_rounds: int = 20
) -> PackedByteArray:
    return encrypt_raw(NCrypt.hex_to_raw(a_in), a_ky, a_iv, a_ctr, a_rounds)
```

در ChaCha20 رمزگشایی و رمزگذاری هر دو با XOR کردن داده با Keystream انجام می‌شوند؛ به همین دلیل تابع `decrypt_hex` از همان `encrypt_raw` استفاده می‌کند.

مقادیر پیش‌فرضی که در کد وجود دارند:

| پارامتر | مقدار |
|---|---|
| Key length | 32 bytes / 256-bit |
| Nonce length | 12 bytes / 96-bit |
| Counter | `1` |
| Rounds | `20` |
| Variant | RFC 7539 / IETF ChaCha20 |

برای Nonce دوازده‌بایتی، State به این صورت ساخته می‌شود:

```text
state[0..3]   = "expand 32-byte k"
state[4..11]  = 8 کلمه‌ی 32 بیتی Key، little-endian
state[12]     = Counter (32-bit)
state[13..15] = سه کلمه‌ی 32 بیتی Nonce، little-endian
```

20 دور یعنی 10 بار اجرای Double Round؛ هر Double Round شامل Column Round و Diagonal Round است. در انتها State اولیه به State نهایی اضافه می‌شود و 64 بایت Keystream تولید می‌شود.

اسکریپت مستقل `tools/solve_flag.py` همین الگوریتم را با Python استاندارد پیاده‌سازی کرده و به هیچ کتابخانه‌ی رمزنگاری خارجی وابسته نیست.

اجرا:

```bash
python3 tools/solve_flag.py
```

خروجی:

```text
DrWeb2024{Pr4153_7h3_50uRc3_c0D3}
```

---

## 9. Flag نهایی

```text
DrWeb2024{Pr4153_7h3_50uRc3_c0D3}
```

عبارت داخل Flag به شکل Leetspeak نوشته شده است:

```text
Pr4153_7h3_50uRc3_c0D3
Praise_the_source_code
```

این عبارت با سرنخ «متن‌باز عالیه» در توضیح چالش هم‌راستا است.

---

## 10. اجرای کامل از ابتدا تا انتها

نیازمندی‌ها:

- 7-Zip CLI (`7z`) برای بازکردن RAR
- Python 3.10+
- `cryptography` برای AES-256-CFB
- `zstandard` Python package یا برنامه‌ی `zstd` برای GDSC
- در صورت اجرای اسکنر اختیاری Key: `gcc` و OpenSSL development headers

نصب وابستگی‌های Python:

```bash
python3 -m pip install -r tools/requirements.txt
```

اجرای همه مراحل:

```bash
bash tools/run_all.sh
```

یا اجرای مرحله‌ای:

```bash
# 1) استخراج RAR
7z x original/EverlastingReverse.rar -oraw -pdrweb -y

# 2) بازکردن لودر NRV2E
python3 tools/unpack_nrv2e.py raw/game.exe work/unpacked.bin

# 3) (اختیاری) پیدا کردن AES key در تصویر بازشده
# gcc -O3 -Wno-deprecated-declarations tools/scan_pck_key.c -lcrypto -o work/scan_pck_key
# work/scan_pck_key work/unpacked.bin raw/game.pck

# 4) استخراج PCK
python3 tools/decrypt_pck.py raw/game.pck project_recovered

# 5) بازسازی GDScriptها
python3 tools/decompile_gdsc.py project_recovered

# 6) رمزگشایی Flag
python3 tools/solve_flag.py
```

---

## 11. محتوای بسته‌ی تحویلی

```text
EverlastingReverse_Writeup/
├── README.md
├── original/
│   └── EverlastingReverse.rar
├── artifacts/
│   ├── game.exe
│   └── game.pck
├── project_recovered/
│   ├── main.gdc
│   ├── main.gd                 # بازسازی‌شده از Token stream
│   ├── NCrypt/
│   │   ├── Cipher/CHACHA.gdc
│   │   ├── Cipher/CHACHA.gd
│   │   ├── Cipher/ARCFOUR.gdc/.gd
│   │   ├── Hash/SHA256.gdc/.gd
│   │   ├── Hash/HMACSHA256.gdc/.gd
│   │   ├── Hash/SIPHASH.gdc/.gd
│   │   └── PRNG/CSPRNG.gdc/.gd
│   └── ... سایر منابع و Assetهای استخراج‌شده ...
├── tools/
│   ├── unpack_nrv2e.py
│   ├── scan_pck_key.c
│   ├── decrypt_pck.py
│   ├── decompile_gdsc.py
│   ├── solve_flag.py
│   ├── run_all.sh
│   └── requirements.txt
└── evidence/
    ├── archive_listing.txt
    ├── pck_header.txt
    ├── key_scan.txt
    ├── verification.txt
    ├── project_manifest.txt
    └── SHA256SUMS.txt
```

---

## 12. منابع فنی

برای قالب‌ها و الگوریتم‌های مورد استفاده:

- Godot 4.3 — `gdscript_tokenizer_buffer.cpp`: <https://github.com/godotengine/godot/blob/4.3/modules/gdscript/gdscript_tokenizer_buffer.cpp>
- Godot 4.3 — `gdscript_tokenizer.h`: <https://github.com/godotengine/godot/blob/4.3/modules/gdscript/gdscript_tokenizer.h>
- Godot PCK format notes: <https://reverseengineering.wiki/index.php/Format:Godot_PCK>
- GDScript binary tokenizer format notes: <https://reverseengineering.wiki/index.php/Format:GDScript_binary_tokens>
- UCL NRV2E decoder reference: <https://github.com/korczis/ucl/blob/master/src/n2e_d.c>

**یادداشت بازتولید:** خروجی `.gd` داخل بسته از Token stream بازسازی شده است؛ بنابراین فاصله‌گذاری و Commentهای اصلی تضمین‌شده نیستند. مقادیر ثابت، Identifierها، ترتیب Tokenها و منطق استخراج Key/Nonce از فایل‌های واقعی چالش خوانده شده‌اند. اسکریپت `solve_flag.py` مستقل است و Flag را مستقیماً با مقادیر بازیابی‌شده تولید می‌کند.
