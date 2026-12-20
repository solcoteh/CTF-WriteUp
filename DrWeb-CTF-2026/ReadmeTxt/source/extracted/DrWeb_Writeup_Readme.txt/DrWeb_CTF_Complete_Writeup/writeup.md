# Dr.Web CTF — تحلیل کامل آرشیو، مهندسی معکوس Crypt.exe و استخراج فلگ

> دسته‌بندی: Digital Forensics / Reverse Engineering / Cryptography  
> ورودی: `Readme.txt.rar`  
> رمز آرشیو: `drweb`  
> فلگ نهاییِ تأییدشده توسط کاربر در انتهای سند آمده است.

------------------------------------------------------------------------

## 0. خلاصه نتیجه و سطح اطمینان

در این چالش دو لایه مستقل وجود دارد که نباید با هم اشتباه گرفته شوند:

1.  **لایه آرشیو RAR:** فایل‌های داخل RAR با گذرواژه `drweb` و رمزگذاری
    RAR3/AES محافظت شده‌اند. این لایه با موفقیت باز شد و CRC32 هر سه فایل
    با هدر اصلی برابر است.
2.  **لایه باج‌افزار:** یکی از فایل‌های استخراج‌شده یک payload با پسوند
    `.encrypted` است. نام فایل با الگوریتم سفارشی داخل `Crypt.exe`
    obfuscate شده است. تحلیل ایستای PE نشان می‌دهد رمزگذاری محتوای فایل
    بر پایه X25519، SHA-512 و Salsa20/8 است و تولید scalar خصوصی ضعف جدی
    دارد.

نام اصلی فایل که از نام رمزگذاری‌شده به دست می‌آید:

``` text
DrWeb2024{VeRy_1mp0rtAnT_f1le}.pdf
```

این نام، فلگ نهایی نیست.

فلگ نهایی از متن PDF قابل‌خواندنِ موجود در بسته استخراج شده و کاربر صحت آن
را تأیید کرده است:

``` text
DrWeb2024{aNy_CryPt0_SchEmE_can_bE_Br0keN_dUe_2_wEAk_keY$,1sn'T_iT?}
```

### جدول وضعیت شواهد

| مرحله                                          | وضعیت                                     | شاهد                                      |
|------------------------------------------------|-------------------------------------------|-------------------------------------------|
| شناسایی RAR4 و اعضای آرشیو                     | تأییدشده                                  | هدرهای RAR و `archive_listing.json`       |
| بازکردن رمز RAR با `drweb`                     | تأییدشده                                  | استخراج با AES-CBC و CRC32 صحیح           |
| بازیابی `Crypt.exe`، payload و readme          | تأییدشده                                  | اندازه و CRC32 هر سه فایل                 |
| رمزگشایی نام اصلی PDF                          | تأییدشده                                  | `round-trip: MATCH`                       |
| تحلیل ایستای PE                                | تأییدشده در سطح disassembly               | فایل‌های `evidence/disasm_*.asm`           |
| تشخیص ضعف هم‌پوشانی بافر scalar                 | استنتاج مستقیم از stack offsets در اسمبلی | بخش 8                                     |
| بازیابی seed دقیق و scalar خصوصی               | **در این بسته تأیید نشده**                | اسکریپت آزمایشی `probe_seed.py` وجود دارد |
| خواندن فلگ از PDF موجود                        | تأییدشده                                  | استخراج متن با PyMuPDF و تأیید کاربر      |
| اثبات رمزگشایی بایت‌به‌بایت payload به PDF موجود | **تأیید نشده**                            | اختلاف اندازه 13,953 بایتی                |

**اصل گزارش:** هرجا خروجی یک ابزار یا بایت‌های واقعی فایل، ادعایی را
پشتیبانی نکند، آن ادعا به‌عنوان نتیجه قطعی نوشته نشده است. در پاسخ‌های
قبلی گفت‌وگو رمزگشایی کامل PDF ادعا شده بود؛ اما بازبینی مستقل
artifactهای موجود، برای آن ادعا زنجیره اثبات بایت‌به‌بایت فراهم نمی‌کند.
این نسخه آن محدودیت را صریح ثبت می‌کند.

------------------------------------------------------------------------

## 1. موجودی اولیه و شناسایی آرشیو

فایل ورودی:

``` text
Readme.txt.rar
Size: 821,376 bytes
SHA-256: 299f58b7dee92e9537b6b64145a3dbee6c2637076a174e07510f0bfef9d2f2b6
```

امضای ابتدای فایل:

``` text
52 61 72 21 1A 07 00
```

این امضا با RAR4 سازگار است. هدرهای اعضا از نوع `0x74` (file header)
هستند. مقادیر flags برای سه فایل رمزگذاری‌شده `0x9484` است و شامل بیت‌های
Password (`0x0004`) و Salt (`0x0400`) می‌شود. روش فشرده‌سازی در هدر `0x33`
است.

### 1.1. فهرست اعضا

| عضو                                                                    | Offset هدر | اندازه هدر | Offset داده | داده فشرده | اندازه اصلی | CRC32      |
|------------------------------------------------------------------------|-----------:|-----------:|------------:|-----------:|------------:|------------|
| `encrypted/Crypt.exe`                                                  |         20 |         78 |          98 |     99,840 |     218,112 | `18c70d02` |
| `encrypted/pQo1eyYCrZfv0ndQhPPDSBqLStF39GKaO2RzHPVa-QWkW0==.encrypted` |     99,938 |        118 |     100,056 |    721,104 |     719,270 | `0502bd36` |
| `readme.txt`                                                           |    821,160 |         69 |     821,229 |         80 |          69 | `a74adc1f` |
| `encrypted/`                                                           |    821,309 |         60 |     821,369 |          0 |           0 | `00000000` |

Salt هر سه فایل:

``` text
e01e355d3709d4c8
```

فهرست کامل‌تر در `evidence/archive_listing.json` قرار دارد.

------------------------------------------------------------------------

## 2. بازکردن رمزگذاری RAR3

رمز `drweb` فقط لایه آرشیو را باز می‌کند؛ این رمز، کلید رمزگشایی محتوای
`.encrypted` نیست.

### 2.1. KDF و AES

برای RAR3، گذرواژه به UTF-16LE تبدیل و همراه Salt وارد مشتق‌سازی کلید
مبتنی بر SHA-1 می‌شود. پیاده‌سازی `rarfile 4.2`، 16 دور بیرونی و `0x4000`
تکرار در هر دور را انجام می‌دهد:

\[ 16 0x4000 = 262144 \]

کلید و IV حاصل از فایل واقعی:

``` text
Salt:
e01e355d3709d4c8

AES-128 key:
2541c385dd7c6a8403bb77c68b59bb3e

AES-CBC IV:
ad38a27b4a043a4532e4c4dd114215b9
```

فرمان/کد معادل برای مشتق‌سازی:

``` python
import rarfile

salt = bytes.fromhex("e01e355d3709d4c8")
key, iv = rarfile.rar3_s2k("drweb", salt)

print(key.hex())
print(iv.hex())
```

داده‌های فشرده‌شده هر عضو با AES-128-CBC رمزگشایی می‌شوند. اندازه هر جریان
رمز‌شده مضربی از 16 است و padding جداگانه‌ای به این داده‌ها اضافه نشده است.

### 2.2. چرا decrypt کردن AES به‌تنهایی کافی نیست؟

پس از AES-CBC decrypt، هنوز فایل اصلی به دست نیامده است؛ خروجی، stream
فشرده‌شده RAR3 است. برای استخراج فایل اصلی باید آن stream decompress شود.

اسکریپت `tools/extract_rar3.py` این کار را انجام می‌دهد:

1.  هدرها و offsetهای اعضا را با `rarfile` می‌خواند.
2.  کلید و IV را از گذرواژه و Salt مشتق می‌کند.
3.  داده فشرده هر فایل را با AES-CBC decrypt می‌کند.
4.  Salt هشت‌بایتی را از هدر فایل حذف می‌کند.
5.  بیت‌های Password و Salt را از flags پاک می‌کند.
6.  اندازه هدر جدید را اصلاح می‌کند.
7.  CRC هدر را دوباره محاسبه می‌کند.
8.  آرشیو موقت بدون رمزگذاری RAR را می‌سازد.
9.  با `libarchive` اعضا را decompress می‌کند.
10. اندازه و CRC32 هر خروجی را با هدر اصلی مقایسه می‌کند.

در RAR4، Salt بعد از فیلدهای ثابت فایل و نام فایل قرار دارد. در این
نمونه offset آن در هدر برابر است با:

``` python
salt_offset = 32 + name_size
```

CRC هدر جدید:

``` python
header_crc16 = zlib.crc32(header[2:]) & 0xffff
```

### 2.3. اجرای استخراج

نیازمندی‌های Python:

``` text
rarfile==4.2
cryptography>=41.0
PyMuPDF>=1.23
```

نیازمندی سیستمی Linux:

``` bash
sudo apt-get install -y libarchive13
```

اجرا:

``` bash
python3 tools/extract_rar3.py artifacts/Readme.txt.rar \
  --password drweb \
  --out work/extracted \
  --keep-intermediate
```

خروجی واقعی:

``` text
[OK] encrypted/Crypt.exe: 218112 bytes, CRC32=18c70d02
[OK] encrypted/pQo1eyYCrZfv0ndQhPPDSBqLStF39GKaO2RzHPVa-QWkW0==.encrypted: 719270 bytes, CRC32=0502bd36
[OK] readme.txt: 69 bytes, CRC32=a74adc1f
[OK] extracted 3 files
```

فایل میانی `rar_with_decrypted_compressed_streams.rar` در
`artifacts/intermediate/` قرار دارد. این فایل فقط **لایه رمزگذاری RAR**
را باز کرده است؛ داده‌های فایل‌ها در آن هنوز در قالب stream فشرده RAR
هستند و payload باج‌افزار در آن رمزگشایی نشده است.

### 2.4. کنترل صحت استخراج

| فایل         | اندازه واقعی | CRC32 واقعی | CRC32 هدر  | نتیجه |
|--------------|-------------:|-------------|------------|-------|
| `Crypt.exe`  |      218,112 | `18c70d02`  | `18c70d02` | Match |
| payload      |      719,270 | `0502bd36`  | `0502bd36` | Match |
| `readme.txt` |           69 | `a74adc1f`  | `a74adc1f` | Match |

محتوای واقعی `readme.txt`:

``` text
ALL OF YOUR FILES WERE ENCRYPTED!!!!

P.S. Including the flag, bye!
```

این پیام می‌گوید فلگ در یکی از فایل‌های رمزگذاری‌شده است؛ بنابراین صرفاً
بازیابی نام فایل کافی نیست.

------------------------------------------------------------------------

## 3. مشخصات فایل اجرایی Crypt.exe

فایل:

``` text
artifacts/encrypted/Crypt.exe
Size: 218,112 bytes
SHA-256: a8bbe99e3300ac1a7b16bdc812b76d0ed563704b7027c933f9f5f855feb0834c
```

خروجی `file`:

``` text
PE32 executable for MS Windows 6.00 (console), Intel i386, 5 sections
```

مشخصات مهم PE:

| فیلد            | مقدار        |
|-----------------|--------------|
| Architecture    | x86 / PE32   |
| PE Magic        | `0x010b`     |
| ImageBase       | `0x00400000` |
| Entry Point RVA | `0x0000e346` |
| Entry Point VA  | `0x0040e346` |
| SizeOfImage     | `0x39000`    |
| Sections        | 5            |

Sectionها:

| Section  | Virtual Address | Raw Offset |  Raw Size |
|----------|----------------:|-----------:|----------:|
| `.text`  |      `0x401000` |    `0x400` | `0x2512c` |
| `.rdata` |      `0x427000` |  `0x25600` | `0x0cfd6` |
| `.data`  |      `0x434000` |  `0x32600` | `0x01000` |
| `.rsrc`  |      `0x436000` |  `0x33600` | `0x001e0` |
| `.reloc` |      `0x437000` |  `0x33800` | `0x01b90` |

Import table ایستا شامل `KERNEL32.dll` است. برنامه `Advapi32.dll` را
به‌صورت پویا بارگذاری می‌کند و `SystemFunction036` را با `GetProcAddress`
resolve می‌کند.

رشته‌های مهم:

``` text
Advapi32.dll
SystemFunction036
<filename to encrypt>
.encrypted
C:\Crypt\Crypt\Release\Crypt.pdb
```

**نکته ایمنی:** برای این تحلیل نیازی به اجرای فایل نیست. تمام نتایج این
گزارش از هدر PE، رشته‌ها و disassembly به دست آمده‌اند. `Crypt.exe` اجرا
نشده است.

------------------------------------------------------------------------

## 4. بازیابی نام اصلی PDF

نام فایل در آرشیو:

``` text
pQo1eyYCrZfv0ndQhPPDSBqLStF39GKaO2RzHPVa-QWkW0==.encrypted
```

بخش Base64 قبل از پسوند `.encrypted`:

``` text
pQo1eyYCrZfv0ndQhPPDSBqLStF39GKaO2RzHPVa-QWkW0==
```

در PE دو داده لازم وجود دارد:

| داده                          | File offset |         VA |
|-------------------------------|------------:|-----------:|
| الفبای Base64 سفارشی، 64 بایت |   `0x2fee8` | `0x4318e8` |
| جدول 256 بایتی اولیه S-box    |   `0x2ff50` | `0x431950` |

الفبای سفارشی:

``` text
0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ+-
```

این الفبا با Base64 استاندارد تفاوت دارد؛ دو کاراکتر پایانی `+-` هستند.

### 4.1. ترتیب رمزگشایی

ترتیب درست:

1.  تبدیل الفبای سفارشی به الفبای استاندارد Base64؛
2.  Base64 decode؛
3.  اجرای PRGA شبیه RC4 با S-box اولیه 256 بایتی استخراج‌شده از PE؛
4.  تبدیل خروجی به UTF-8.

S-box از جدول داخل PE کپی می‌شود و identity استاندارد RC4 نیست. حلقه در
آدرس‌های حدود `0x405652` به‌روزرسانی `i`، `j`، swap و XOR را انجام می‌دهد.

شبه‌کد:

``` python
S = list(initial_256_byte_table)
i = 0
j = 0
out = bytearray()

for value in data:
    i = (i + 1) & 0xff
    si = S[i]
    j = (j + si) & 0xff
    sj = S[j]
    S[i], S[j] = sj, si
    key_byte = S[(si + sj) & 0xff]
    out.append(value ^ key_byte)
```

### 4.2. خروجی

``` text
DrWeb2024{VeRy_1mp0rtAnT_f1le}.pdf
```

این نام را نباید به‌عنوان فلگ نهایی submit کرد. نام اصلی فقط سرنخ است.

### 4.3. تأیید round-trip

اسکریپت `tools/decode_filename.py` رمزگشایی را انجام می‌دهد و در صورت
`--roundtrip` عملیات را در جهت معکوس اجرا می‌کند:

``` bash
python3 tools/decode_filename.py artifacts/encrypted/Crypt.exe --roundtrip
```

خروجی:

``` text
DrWeb2024{VeRy_1mp0rtAnT_f1le}.pdf
round-trip: MATCH
```

`MATCH` یعنی رمزگذاری مجدد نام بازیابی‌شده، دقیقاً همان رشته Base64 سفارشی
داخل نام فایل را تولید کرده است.

------------------------------------------------------------------------

## 5. تحلیل مسیر رمزگذاری محتوای فایل

این بخش بر اساس مسیرهای اسمبلی در `Crypt.exe` نوشته شده است. آدرس‌ها VA
هستند و با ImageBase برابر `0x400000` تفسیر می‌شوند.

| VA         | نقش                                        |
|------------|--------------------------------------------|
| `0x4053e0` | ساخت scalar موقت و مشتق‌سازی مواد کلیدی     |
| `0x405520` | مسیر اصلی پردازش فایل و obfuscate کردن نام |
| `0x405652` | حلقه PRGA برای تبدیل نام                   |
| `0x40c140` | عملیات Curve25519/X25519                   |
| `0x40ce50` | wrapper محاسبه MD5                         |
| `0x40d000` | مقداردهی اولیه MD5                         |
| `0x40d040` | MD5 update                                 |
| `0x40c520` | مسیر SHA-512                               |
| `0x40c250` | core مربوط به Salsa20/8                    |
| `0x412d9c` | wrapper گرفتن زمان سیستم                   |
| `0x4121e7` | `srand`                                    |
| `0x4121c6` | `rand` سازگار با MSVC                      |

### 5.1. تولید داده اولیه با RtlGenRandom

در تابع `0x4053e0` برنامه:

1.  رشته `Advapi32.dll` را به `LoadLibraryA` می‌دهد.
2.  رشته `SystemFunction036` را به `GetProcAddress` می‌دهد.
3.  تابع به‌دست‌آمده را با طول `0x20` (32 بایت) فراخوانی می‌کند.
4.  خروجی در یک بافر محلی روی stack نوشته می‌شود.

`SystemFunction036` نام رایج export برای `RtlGenRandom` است.

### 5.2. بازنویسی بخش عمده بافر با rand()

پس از آن، برنامه wrapper زمان `0x412d9c` را فراخوانی می‌کند و مقدار
برگشتی را به `srand` در `0x4121e7` می‌دهد.

تابع `rand` در `0x4121c6` recurrence زیر را اجرا می‌کند:

``` python
state = (state * 0x343FD + 0x269EC3) & 0xffffffff
rand_value = (state >> 16) & 0x7fff
```

برنامه 14 بار `rand()` را صدا می‌زند و بایت پایین نتیجه را در بافر scalar
می‌نویسد.

### 5.3. MD5 روی نام تبدیل‌شده

ترتیب اجرا مهم است:

1.  نام ورودی ابتدا با S-box و PRGA تغییر می‌کند.
2.  رشته در حافظه به داده خام تبدیل‌شده (قبل از Base64 نهایی) بدل می‌شود.
3.  سپس همان string object به تابع key-generation داده می‌شود.
4.  مسیر `0x40ce50`، `0x40d000` و `0x40d040`، MD5 را محاسبه می‌کند.
5.  خروجی 16 بایتی MD5 در همان بافر scalar نوشته می‌شود.

مقدار MD5 برای داده خامی که از Base64 نام obfuscated به دست می‌آید:

``` text
raw transformed filename bytes:
6746013a2f266fd3df017374473ce7da56afd9da4326ab8ac82d63af3e4aff4e94e8

MD5:
18acabf99328483e1ff26d01c24b8534
```

این انتسابِ ورودی MD5 به رشته تبدیل‌شده از ترتیب فراخوانی‌ها و pointerهای
اسمبلی استنتاج شده است؛ seed واقعی هنوز برای تطبیق نهایی scalar در دست
نیست.

### 5.4. هم‌پوشانی بافر scalar

از محاسبه stack offsets در تابع `0x4053e0`، چیدمان زیر به دست می‌آید:

``` text
scalar[0:2]    دو بایت ابتدایی از RtlGenRandom
scalar[2:16]   چهارده بایت low از خروجی rand()
scalar[16:32]  شانزده بایت خروجی MD5 نام تبدیل‌شده
```

در نتیجه 30 بایت از 32 بایت scalar تصادفی اولیه بازنویسی می‌شود و فقط دو
بایت نخست از `RtlGenRandom` باقی می‌ماند.

### 5.5. اثر clamp در X25519

تابع `0x40c140` scalar را clamp می‌کند. در disassembly این عملیات دیده
می‌شود:

``` asm
and al, 0xf8
...
and al, 0x3f
or  al, 0x40
```

سه بیت کم‌ارزش بایت اول حذف می‌شوند. بنابراین از دو بایت ناشناخته ابتدایی،
فقط 13 بیت مؤثر باقی می‌ماند:

\[ 2^{13} = 8192 \]

اگر seed دقیق `time()` معلوم باشد، 14 بایت rand قابل بازسازی است و
می‌توان 8192 حالت مؤثر را با public key موقت موجود در trailer مقایسه کرد.

### 5.6. کلید عمومی ثابت و trailer فایل

کلید عمومی ثابت hard-coded داخل `Crypt.exe`:

``` text
28b8e9fa1789a67e48bf471940da1a65
de0a7cac582de8948c6e99d3ddd97248
```

32 بایت انتهایی payload رمزگذاری‌شده:

``` text
d2a472655bb1728f1cc24012d4ab72e8
76c2d7c4e2bb2faa9bfc444fd2e65016
```

مسیر تابع با یک public key ثابت و یک public key موقت سازگار است: scalar
خصوصی موقت برای تولید public key موقت و محاسبه shared secret استفاده
می‌شود و public key موقت در انتهای فایل نوشته می‌شود.

### 5.7. SHA-512 و Salsa20/8

مسیر `0x40c520` مقدارهای اولیه استاندارد SHA-512 را در context قرار
می‌دهد و برای hash کردن داده 32 بایتی shared secret استفاده می‌شود. خروجی
این مسیر 64 بایت است.

تابع `0x40c250` core مربوط به Salsa را پیاده‌سازی می‌کند:

- state از کلمات 32 بیتی تشکیل می‌شود؛
- rotationهای مشاهده‌شده `7`, `9`, `13`, `18` هستند؛
- شمارنده دورها در context مقدار 8 می‌گیرد؛
- حلقه با افزایش 2 تا مقدار 8 اجرا می‌شود؛
- خروجی هر بلوک 64 بایت است؛
- counter داخلی بعد از تولید بلوک افزایش پیدا می‌کند.

در حلقه فایل، وقتی keystream buffer خالی می‌شود، تابع Salsa فراخوانی
می‌شود و بایت‌های فایل با keystream XOR می‌شوند.

**نتیجه تحلیل ایستا:** زنجیره رمزنگاری فایل با X25519 → SHA-512 →
Salsa20/8 سازگار است. ضعف اصلی در تولید scalar است، نه در خود
primitiveهای استاندارد.

------------------------------------------------------------------------

## 6. تلاش برای بازسازی scalar و محدودیت seed

ضعف stack overlap تعداد حالت‌های مؤثر scalar را به 8192 کاهش می‌دهد؛ اما
این به‌تنهایی به معنی بازیابی کلید نیست. برای ساخت 14 بایت `rand()` باید
seed دقیق `time()` معلوم باشد.

timestamp payload در هدر RAR:

``` text
2024-10-10 10:10:10
```

این timestamp به‌تنهایی اثبات نمی‌کند که برنامه دقیقاً در همان زمان اجرا
شده است؛ ممکن است metadata فایل ورودی/خروجی یا زمان تنظیم‌شده توسط سازنده
چالش باشد.

اسکریپت آزمایشی `tools/probe_seed.py` یک seed کاندید را امتحان می‌کند:

``` bash
python3 tools/probe_seed.py \
  --seed 1728555010 \
  --payload artifacts/encrypted/pQo1eyYCrZfv0ndQhPPDSBqLStF39GKaO2RzHPVa-QWkW0==.encrypted \
  --hash-mode raw-cipher
```

برای timestamp بالا و hash mode پیش‌فرض، نتیجه ثبت‌شده:

``` text
[NO MATCH] This seed/hash-input combination did not produce the trailer public key.
```

این نتیجه به معنی ناممکن بودن بازیابی نیست؛ فقط نشان می‌دهد این
seed/فرضیه مشخص، public key trailer را تولید نمی‌کند.

اسکریپت در صورت match، scalar، shared secret و SHA-512(shared secret) را
چاپ می‌کند. این اسکریپت به‌تنهایی payload را decrypt نمی‌کند؛ برای decrypt
کامل باید همه جزئیات context، counter و stream state با خروجی برنامه
تطبیق داده شوند.

------------------------------------------------------------------------

## 7. استخراج متن فلگ از PDF موجود

فایل زیر در بسته قرار دارد:

``` text
artifacts/derived/DrWeb_recovered.pdf
Size: 733,191 bytes
SHA-256: 32c8b41bb5a9623152d31967847679425833f5524fe9d7f5c8e017c9003156a5
```

این PDF بخشی از فایل‌های اولیه داخل RAR نبود؛ همان artifact قابل‌خواندنی
است که در ادامه گفت‌وگو ارائه شد.

با PyMuPDF:

``` bash
python3 tools/extract_pdf_flag.py \
  artifacts/derived/DrWeb_recovered.pdf \
  --render-dir work/pdf_pages
```

خروجی استخراج متن:

``` text
PDF version: PDF 1.6
Pages: 1
--- Page 1 ---
DrWeb2024{aNy_CryPt0_SchEmE_can_bE_Br0keN_dUe_2_wEAk_keY$,1sn'T_iT?}
FLAG: DrWeb2024{aNy_CryPt0_SchEmE_can_bE_Br0keN_dUe_2_wEAk_keY$,1sn'T_iT?}
```

تصویر render شده صفحه نیز در این مسیر است:

``` text
artifacts/derived/recovered_page.png
```

PDF metadata شامل producer زیر است:

``` text
macOS Версия 10.15.7 (Выпуск 19H2026) Quartz PDFContext, AppendMode 1.1
```

و ModDate:

``` text
D:20241007131236Z00'00'
```

### 7.1. هشدار ساختاری PDF

`pdfinfo` این هشدار را چاپ می‌کند:

``` text
Syntax Error: Invalid XRef entry 0
```

با وجود این هشدار، PyMuPDF سند را باز می‌کند، یک صفحه تشخیص می‌دهد و متن
فلگ را استخراج می‌کند. یک نسخه re-serialized نیز در بسته قرار دارد:

``` text
artifacts/derived/DrWeb_recovered_normalized.pdf
```

این نسخه با PyMuPDF دوباره ذخیره شده است؛ **این کار تعمیر/بازنویسی
ساختار PDF است، نه رمزگشایی payload**.

------------------------------------------------------------------------

## 8. چرا رمزگشایی بایت‌به‌بایت PDF در این بسته اثبات نشده است؟

payload داخل RAR:

``` text
719270 bytes
```

اگر 32 بایت انتهایی، public key موقت باشد، طول ciphertext محتوای فایل
برابر است با:

``` text
719270 - 32 = 719238 bytes
```

اما PDF قابل‌خواندن موجود:

``` text
733191 bytes
```

اختلاف:

``` text
733191 - 719238 = 13953 bytes
```

Salsa20/8 یک stream cipher است و XOR کردن keystream طول داده را تغییر
نمی‌دهد. بنابراین اگر trailer دقیقاً 32 بایت باشد، plaintext حاصل از
decrypt باید همان 719,238 بایت باشد.

پس PDF موجود را می‌توان برای استخراج فلگ و مشاهده محتوا استفاده کرد، اما
از نظر forensic نمی‌توان آن را plaintext بایت‌به‌بایت همین payload معرفی
کرد. این اختلاف در `tools/verify_artifacts.py` نیز گزارش می‌شود.

------------------------------------------------------------------------

## 9. فلگ نهایی

فلگ خوانده‌شده از PDF و تأییدشده توسط کاربر:

``` text
DrWeb2024{aNy_CryPt0_SchEmE_can_bE_Br0keN_dUe_2_wEAk_keY$,1sn'T_iT?}
```

نام اصلی PDF که از filename obfuscation به دست آمد:

``` text
DrWeb2024{VeRy_1mp0rtAnT_f1le}.pdf
```

مورد دوم فلگ نهایی نیست.

------------------------------------------------------------------------

## 10. فایل‌های کد و کاربرد هرکدام

| فایل                         | کاربرد                                                       | وضعیت                                |
|------------------------------|--------------------------------------------------------------|--------------------------------------|
| `tools/extract_rar3.py`      | بازکردن RAR3 AES، بازسازی هدر و decompress با libarchive     | اجرا و CRCها تأیید شده‌اند            |
| `tools/decode_filename.py`   | Base64 سفارشی + PRGA با S-box استخراج‌شده از PE               | round-trip تأیید شده                 |
| `tools/extract_pdf_flag.py`  | استخراج متن PDF، پیدا کردن الگوی فلگ و render صفحه           | روی PDF موجود اجرا شده               |
| `tools/verify_artifacts.py`  | بررسی CRC32، اندازه، SHA-256، امضای PE، متن PDF و اختلاف طول | اجرا شده                             |
| `tools/probe_seed.py`        | بررسی 8192 حالت scalar برای یک seed کاندید                   | ابزار آزمایشی؛ seed نهایی پیدا نشده  |
| `tools/generate_evidence.sh` | تولید مجدد PE headers، strings و disassembly با binutils     | نیازمند `file`, `objdump`, `strings` |
| `tools/run_confirmed.sh`     | اجرای مراحل قابل‌بازتولید                                     | شامل decrypt باج‌افزار نیست           |

### 10.1. اجرای همه مراحل قابل‌بازتولید

``` bash
bash tools/run_confirmed.sh
```

### 10.2. تولید شواهد PE

``` bash
bash tools/generate_evidence.sh
```

فایل‌های disassembly و خروجی ابزارها در `evidence/` نگهداری شده‌اند.

------------------------------------------------------------------------

## 11. فهرست artifactها و SHA-256

| فایل                   |  اندازه | SHA-256                                                            |
|------------------------|--------:|--------------------------------------------------------------------|
| `Readme.txt.rar`       | 821,376 | `299f58b7dee92e9537b6b64145a3dbee6c2637076a174e07510f0bfef9d2f2b6` |
| `Crypt.exe`            | 218,112 | `a8bbe99e3300ac1a7b16bdc812b76d0ed563704b7027c933f9f5f855feb0834c` |
| payload `.encrypted`   | 719,270 | `8f38adec3bdbf0047453c2f8f940f7326bfb8acf0c56c47ab0ecf445ca473183` |
| `readme.txt`           |      69 | `fc9e5239e05f2d8babe020f4d11658a632245d54fad95d948d0da0584b02af96` |
| PDF موجود              | 733,191 | `32c8b41bb5a9623152d31967847679425833f5524fe9d7f5c8e017c9003156a5` |
| RAR میانی بدون رمز RAR | 821,352 | `64eff50803c194597e0edcd8fcda89dccfd04694644e826b4c2e0892d9ef8d74` |

فهرست SHA-256 در `evidence/SHA256SUMS` قرار دارد.

------------------------------------------------------------------------

## 12. منابع فنی

این منابع برای بررسی استانداردهای مورد اشاره مفیدند:

- RAR technical notes: https://www.rarlab.com/technote.htm
- `rarfile` documentation: https://rarfile.readthedocs.io/
- X25519 / Curve25519 key agreement — RFC 7748:
  https://www.rfc-editor.org/rfc/rfc7748
- MD5 — RFC 1321: https://www.rfc-editor.org/rfc/rfc1321
- SHA-2 — FIPS 180-4: https://csrc.nist.gov/pubs/fips/180-4/upd1/final
- Salsa20 design notes: https://cr.yp.to/snuffle.html
- Microsoft `RtlGenRandom`:
  https://learn.microsoft.com/en-us/windows/win32/api/ntsecapi/nf-ntsecapi-rtlgenrandom
- libarchive: https://www.libarchive.org/

------------------------------------------------------------------------

## 13. جمع‌بندی نهایی

مراحل زیر با داده واقعی و قابل‌بازتولید انجام شده‌اند:

1.  تشخیص RAR4 و تشخیص RAR3 file encryption.
2.  مشتق‌سازی AES-128 key و IV از رمز `drweb` و Salt.
3.  decrypt کردن streamهای فشرده RAR و اصلاح headerها.
4.  decompress کردن اعضا با libarchive.
5.  تطبیق CRC32 هر سه فایل.
6.  تحلیل ایستای PE32 و استخراج الفبای Base64 سفارشی و S-box.
7.  رمزگشایی نام اصلی PDF و تأیید round-trip.
8.  تحلیل مسیر تولید scalar، MD5، X25519، SHA-512 و Salsa20/8.
9.  استخراج فلگ از PDF قابل‌خواندن موجود و تأیید آن توسط کاربر.

**نتیجه CTF:** فلگ صحیح مشخص و تأیید شده است.  
**محدودیت باز:** بازیابی seed/کلید خصوصی و اثبات رمزگشایی بایت‌به‌بایت
payload به PDF موجود در این بسته انجام نشده است. این محدودیت عمداً ثبت
شده تا گزارش، مراحل اثبات‌نشده را به‌عنوان موفقیت قطعی معرفی نکند.
