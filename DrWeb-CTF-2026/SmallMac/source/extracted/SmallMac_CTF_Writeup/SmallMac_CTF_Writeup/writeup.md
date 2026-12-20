# Write-up کامل چالش CTF — SmallMac

> **فلگ نهایی:** `DrWeb2024{T1m3_7o_G3t_5w1F7y}`
>
> رمز آرشیو ورودی: `drweb`

## فهرست مطالب

1. معرفی و خلاصه‌ی راه‌حل
2. فایل‌های تحویلی و موجودی آرشیو
3. استخراج ZIP رمزگذاری‌شده
4. شناسایی اپلیکیشن macOS
5. تحلیل اولیه‌ی Mach-O
6. پیدا کردن توابع رمزنگاری
7. استخراج ثابت‌ها: seed، nonce، ciphertext و tag
8. ساخت کلید SHA-256
9. رمزگشایی مسیر AES-GCM و شناسایی فلگ جعلی
10. رمزگشایی مسیر ChaCha20-Poly1305 و به‌دست‌آوردن فلگ واقعی
11. اسکریپت کامل حل
12. بازتولید مرحله‌به‌مرحله از ابتدا
13. خطاهای رایج و نکات فنی
14. فهرست فایل‌های بسته‌ی تحویلی
15. جمع‌بندی

---

## 1. معرفی و خلاصه‌ی راه‌حل

فایل چالش `SmallMac.zip` یک اپلیکیشن macOS به نام `CTF.app` را در خود دارد. پس از استخراج، فایل اجرایی اصلی در مسیر زیر قرار می‌گیرد:

```text
CTF.app/Contents/MacOS/CTF
```

این فایل یک باینری Mach-O با معماری `x86_64` است. در تحلیل ایستای آن، وابستگی‌های CryptoKit و دو مسیر رمزگشایی Authenticated Encryption پیدا می‌شوند:

- **AES-GCM** که خروجی آن یک رشته‌ی صریحاً جعلی با پیشوند `NotFlag` است.
- **ChaCha20-Poly1305** که خروجی آن فلگ معتبر چالش است.

هر دو مسیر از کلیدی استفاده می‌کنند که با SHA-256 از یک رشته‌ی seed ساخته می‌شود. کلید و داده‌ها با موفقیت از طریق اعتبارسنجی tag تأیید می‌شوند؛ بنابراین خروجی صرفاً حاصل حدس یا جست‌وجوی رشته‌ها نیست.

روند کلی:

```text
SmallMac.zip
   │  password: drweb
   ▼
CTF.app
   │
   ▼
Mach-O x86_64 static analysis
   │
   ├── CryptoKit.SHA256
   ├── AES.GCM.open ───────────► NotFlag{who_the_hell_put_this_one_here?}
   │                               (decoy)
   │
   └── ChaChaPoly.open ────────► DrWeb2024{T1m3_7o_G3t_5w1F7y}
                                   (real flag)
```

### نکته‌ی مهم درباره‌ی دو نوع AES

در این چالش دو موضوع مستقل وجود دارد:

1. خود فایل ZIP با **WinZip AES-256** رمزگذاری شده است. این رمزگذاری فقط برای باز کردن آرشیو است.
2. داخل اپلیکیشن، یک مسیر رمزنگاری **AES-GCM** وجود دارد که بخشی از منطق چالش است و خروجی آن فلگ جعلی است.

این دو را نباید با هم اشتباه گرفت.

---

## 2. فایل‌های تحویلی و موجودی آرشیو

فایل اولیه‌ی دریافتی:

```text
SmallMac.zip
```

اندازه‌ی آرشیو: `409,158` بایت. آرشیو شامل پوشه‌ی `CTF.app` است. پس از استخراج، فایل‌های مهم عبارت‌اند از:

| مسیر داخل آرشیو | اندازه‌ی بازشده (بایت) | کاربرد |
|---|---:|---|
| `CTF.app/Contents/Info.plist` | 1,361 | متادیتای اپلیکیشن macOS |
| `CTF.app/Contents/MacOS/CTF` | 107,536 | فایل اجرایی Mach-O و هدف اصلی تحلیل |
| `CTF.app/Contents/PkgInfo` | 8 | اطلاعات نوع بسته‌ی macOS |
| `CTF.app/Contents/Resources/AppIcon.icns` | 154,636 | آیکون برنامه |
| `CTF.app/Contents/Resources/Assets.car` | 231,720 | منابع و assetهای رابط کاربری |
| `CTF.app/Contents/Resources/CTF.momd/CTF.mom` | 1,312 | مدل Core Data |
| `CTF.app/Contents/Resources/CTF.momd/CTF.omo` | 1,944 | مدل کامپایل‌شده‌ی Core Data |
| `CTF.app/Contents/Resources/CTF.momd/VersionInfo.plist` | 287 | اطلاعات نسخه‌ی مدل |
| `CTF.app/Contents/_CodeSignature/CodeResources` | 3,406 | منابع امضای کد |

مجموع اندازه‌ی داده‌های بازشده `502,210` بایت است. موجودی کامل و اطلاعات روش فشرده‌سازی/رمزگذاری در `evidence/archive_inventory.txt` آمده است.

---

## 3. استخراج ZIP رمزگذاری‌شده

### 3.1. تشخیص نوع رمزگذاری

اجرای دستور معمولی زیر در بعضی نسخه‌های `unzip` ممکن است با پیامی شبیه این شکست بخورد:

```text
need PK compat. v5.1 (can do v4.6)
```

علت این است که فایل با قابلیت **WinZip AES** ساخته شده و نسخه‌ی `unzip` نصب‌شده از این روش پشتیبانی نمی‌کند. در metadata فایل‌های ZIP، روش فشرده‌سازی ظاهری `99` و فیلد اضافه‌ی `0x9901` دیده می‌شود؛ این فیلد الگوریتم AES و روش فشرده‌سازی واقعی عضو را مشخص می‌کند.

برای این ورودی، قدرت رمزگذاری AES برابر 256 بیت است و روش فشرده‌سازی واقعی DEFLATE است.

### 3.2. روش ساده با 7-Zip

در سیستم دارای 7-Zip:

```bash
7z x -pdrweb SmallMac.zip -oextracted
```

در macOS می‌توان از برنامه‌هایی مانند Keka نیز برای باز کردن WinZip AES استفاده کرد.

### 3.3. روش Python موجود در بسته

برای آن‌که مراحل به ابزار گرافیکی یا 7-Zip وابسته نباشند، اسکریپت `extract_winzip_aes.py` در بسته قرار داده شده است. این اسکریپت:

1. ساختار ZIP و header محلی هر فایل را می‌خواند.
2. فیلد اضافه‌ی WinZip AES با شناسه‌ی `0x9901` را پیدا می‌کند.
3. با PBKDF2-HMAC-SHA1 و 1000 تکرار، کلید رمزگذاری، کلید HMAC و password verifier را می‌سازد.
4. رمز را با verifier بررسی می‌کند.
5. HMAC-SHA1 ده‌بایتی داده‌ی رمز‌شده را اعتبارسنجی می‌کند.
6. داده را با AES-CTR مطابق قالب WinZip AES رمزگشایی می‌کند.
7. جریان DEFLATE را باز می‌کند و فایل را در مسیر مقصد می‌نویسد.

اجرا:

```bash
python3 -m pip install -r requirements.txt
python3 extract_winzip_aes.py input/SmallMac.zip -o recreated_extraction --password drweb
```

اگر `--password` را حذف کنید، رمز به‌صورت مخفی از ترمینال پرسیده می‌شود:

```bash
python3 extract_winzip_aes.py input/SmallMac.zip -o recreated_extraction
```

پس از استخراج، فایل هدف این است:

```text
recreated_extraction/CTF.app/Contents/MacOS/CTF
```

---

## 4. شناسایی اپلیکیشن macOS

### 4.1. بررسی نوع فایل اجرایی

دستور:

```bash
file extracted/CTF.app/Contents/MacOS/CTF
```

خروجی اصلی:

```text
Mach-O 64-bit x86_64 executable, flags:<NOUNDEFS|DYLDLINK|TWOLEVEL|PIE>
```

این خروجی نشان می‌دهد فایل ELF یا PE نیست؛ یک executable از خانواده‌ی Mach-O برای macOS است.

### 4.2. خواندن Info.plist

دستور در macOS:

```bash
plutil -p extracted/CTF.app/Contents/Info.plist
```

مقادیر مهم:

| کلید | مقدار |
|---|---|
| `CFBundleExecutable` | `CTF` |
| `CFBundleIdentifier` | `drweb.CTF` |
| `CFBundleName` | `CTF` |
| `CFBundleShortVersionString` | `1.0` |
| `CFBundleVersion` | `1` |
| `LSMinimumSystemVersion` | `14.5` |
| `DTPlatformName` | `macosx` |
| `DTPlatformVersion` | `14.5` |
| `DTXcode` | `1540` |

بنابراین هدف یک اپلیکیشن macOS با حداقل نسخه‌ی سیستم‌عامل 14.5 است. لازم نیست برنامه را اجرا کنیم؛ تحلیل ایستا برای استخراج منطق رمزنگاری کافی است.

---

## 5. تحلیل اولیه‌ی Mach-O

### 5.1. استخراج رشته‌ها با strings

اولین بررسی کم‌هزینه، استخراج رشته‌های ASCII از فایل اجرایی است:

```bash
strings -a -n 4 extracted/CTF.app/Contents/MacOS/CTF
```

چند رشته‌ی مهمی که در باینری دیده می‌شوند:

```text
DrWeb CTH
Get flag
BETA
Give Up
Ask Help
v2.0
NotFlag{who_the_hell_put_this_one_here?}
NotFlag{from_DrWeb_with_love}
Made with love by DrWeb
```

همچنین رشته‌های hex زیر در بخش `__cstring` وجود دارند:

```text
7dfef6cb99642e5e26447dd64a448224ea759af3aaf0c70e0d84387d13
311a70d1f2ec7e83c6b56b1418500409f74581657ae6399fcb0afa100a46259b484723c2d7eedd43
311699c71778094e5e33a6b00c3ff0b7
6a73fca12d69e8852c89e95b6d35db0b
```

وجود رشته‌ی `NotFlag{who_the_hell_put_this_one_here?}` یک هشدار واضح است: نباید اولین رشته‌ی شبیه فلگ را بدون بررسی قبول کرد.

### 5.2. بررسی symbolها و وابستگی‌ها

با LLVM:

```bash
llvm-objdump --macho --syms extracted/CTF.app/Contents/MacOS/CTF
```

در فهرست symbolهای undefined، وابستگی‌های زیر دیده می‌شوند:

```text
CryptoKit.SHA256
CryptoKit.SHA256Digest
CryptoKit.SymmetricKey
CryptoKit.AES.GCM.open
CryptoKit.AES.GCM.Nonce
CryptoKit.AES.GCM.SealedBox
CryptoKit.ChaChaPoly.open
CryptoKit.ChaChaPoly.Nonce
CryptoKit.ChaChaPoly.SealedBox
```

این فهرست سرنخ اصلی است: باینری از SHA-256 برای تولید کلید استفاده می‌کند و حداقل دو نوع AEAD یعنی AES-GCM و ChaCha20-Poly1305 را به‌کار می‌برد.

### 5.3. Disassembly

برای disassemble کردن بخش کد:

```bash
llvm-objdump --macho --disassemble --section=__text \
  extracted/CTF.app/Contents/MacOS/CTF > disassembly.txt
```

خروجی کامل در `evidence/disassembly_full.txt` موجود است. بخش‌های رمزنگاری مهم‌تر در `evidence/crypto_disassembly.txt` جدا شده‌اند.

---

## 6. پیدا کردن توابع رمزنگاری

در باینری دو مسیر جداگانه دیده می‌شود.

### 6.1. مسیر AES-GCM

در محدوده‌ی تقریبی آدرس‌های زیر، کد مربوط به AES-GCM دیده می‌شود:

```text
0x1000059a2  شروع تابع/مسیر ساخت SealedBox
0x100005bea  ارجاع به CryptoKit.SHA256
0x100005da6  ساخت SymmetricKey از digest
0x100005e0a  ساخت nonce متنی uint64_const
0x100005f55  ساخت AES.GCM.SealedBox
0x100005fef  فراخوانی AES.GCM.open
```

در همین مسیر، داده‌ی ورودی به SHA-256 می‌رسد و digest به‌عنوان داده‌ی `SymmetricKey` استفاده می‌شود. همچنین nonce از رشته‌ی `uint64_const` ساخته می‌شود.

### 6.2. مسیر ChaCha20-Poly1305

مسیر دیگر از CryptoKit.ChaChaPoly استفاده می‌کند:

```text
0x100006938  ارجاع به CryptoKit.SHA256
0x100006b19  ساخت SymmetricKey از digest
0x100006b6e  ساخت nonce متنی int128_const
0x100006cd1  ساخت ChaChaPoly.SealedBox
0x100006dd8  فراخوانی ChaChaPoly.open
```

این مسیر نیز ورودی متنی را به داده‌ی ASCII تبدیل می‌کند، SHA-256 می‌گیرد و digest را به‌عنوان کلید متقارن استفاده می‌کند.

### 6.3. نکته درباره‌ی seed

رشته‌ی زیر در باینری وجود دارد:

```text
NotFlag{from_DrWeb_with_love}
```

در disassembly، این literal در یک مسیر UI به سازنده‌ی `SwiftUI.Image(systemName:)` داده می‌شود؛ بنابراین صرفاً با مشاهده‌ی xref نمی‌توان ادعا کرد که همان دستور مستقیماً رشته را به تابع SHA-256 می‌دهد. روش درست این است که آن را به‌عنوان candidate seed در نظر بگیریم و نتیجه را با اعتبارسنجی رمزنگاری‌شده بسنجیم.

با محاسبه‌ی SHA-256 همین رشته، هر دو مسیر AEAD با tag معتبر باز می‌شوند و plaintextهای معنادار به دست می‌آیند. این موفقیت در احراز اصالت، seed را به‌صورت عملی تأیید می‌کند.

به بیان دقیق‌تر: باینری مسیر hash کردن یک رشته‌ی ASCII را دارد؛ رشته‌ی `NotFlag{from_DrWeb_with_love}` سرنخ candidate است؛ و موفقیت هر دو AEAD tag تأیید می‌کند که همین رشته داده‌ی درست برای مشتق‌سازی کلید است.

---

## 7. استخراج ثابت‌های رمزنگاری

### 7.1. seed و کلید

```python
seed = b"NotFlag{from_DrWeb_with_love}"
key = hashlib.sha256(seed).digest()
```

خروجی SHA-256:

```text
c6d6c074e8dbf58a77f40a5180eabbaefdb5cb2c531aa5fe6bdc856304db4dee
```

طول کلید 32 بایت (256 بیت) است.

### 7.2. مسیر AES-GCM

| پارامتر | مقدار |
|---|---|
| الگوریتم | AES-GCM |
| nonce (ASCII) | `uint64_const` |
| طول nonce | 12 بایت |
| ciphertext (hex) | `311a70d1f2ec7e83c6b56b1418500409f74581657ae6399fcb0afa100a46259b484723c2d7eedd43` |
| طول ciphertext | 40 بایت |
| tag (hex) | `6a73fca12d69e8852c89e95b6d35db0b` |
| طول tag | 16 بایت |
| AAD | `None` |

### 7.3. مسیر ChaCha20-Poly1305

| پارامتر | مقدار |
|---|---|
| الگوریتم | ChaCha20-Poly1305 |
| nonce (ASCII) | `int128_const` |
| طول nonce | 12 بایت |
| ciphertext (hex) | `7dfef6cb99642e5e26447dd64a448224ea759af3aaf0c70e0d84387d13` |
| طول ciphertext | 29 بایت |
| tag (hex) | `311699c71778094e5e33a6b00c3ff0b7` |
| طول tag | 16 بایت |
| AAD | `None` |

در API کتابخانه‌ی `cryptography`، tag به انتهای ciphertext متصل می‌شود و به تابع `decrypt` داده می‌شود:

```python
plaintext = AEAD(key).decrypt(nonce, ciphertext + tag, None)
```

---

## 8. ساخت کلید SHA-256

برای بازتولید دقیق کلید:

```python
import hashlib

seed = b"NotFlag{from_DrWeb_with_love}"
key = hashlib.sha256(seed).digest()

print(key.hex())
```

خروجی:

```text
c6d6c074e8dbf58a77f40a5180eabbaefdb5cb2c531aa5fe6bdc856304db4dee
```

نکته: خروجی `hexdigest()` یک رشته‌ی 64 کاراکتری hex است؛ اما AESGCM و ChaCha20Poly1305 باید 32 بایت کلید دریافت کنند. به همین دلیل در اسکریپت از `digest()` استفاده شده، نه `hexdigest()`.

---

## 9. رمزگشایی AES-GCM و شناسایی فلگ جعلی

کد:

```python
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

nonce = b"uint64_const"
ciphertext = bytes.fromhex(
    "311a70d1f2ec7e83c6b56b1418500409"
    "f74581657ae6399fcb0afa100a46259b"
    "484723c2d7eedd43"
)
tag = bytes.fromhex("6a73fca12d69e8852c89e95b6d35db0b")

plaintext = AESGCM(key).decrypt(nonce, ciphertext + tag, None)
print(plaintext.decode())
```

خروجی:

```text
NotFlag{who_the_hell_put_this_one_here?}
```

این خروجی از نظر رمزنگاری معتبر است؛ یعنی کلید، nonce، ciphertext و tag با هم سازگارند. اما متن plaintext خودش می‌گوید `NotFlag` و عبارت `who_the_hell_put_this_one_here?` نیز نشانه‌ی طعنه‌آمیز بودن آن است. بنابراین این مسیر یک decoy یا فلگ جعلی است، نه پاسخ نهایی.

نکته‌ی مهم: نباید نتیجه گرفت که چون AES-GCM با موفقیت decrypt شد، پس فلگ درست همان خروجی است. در این چالش الگوریتم دوم هم وجود دارد و باید هر دو مسیر بررسی شوند.

---

## 10. رمزگشایی ChaCha20-Poly1305 و فلگ واقعی

کد:

```python
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305

nonce = b"int128_const"
ciphertext = bytes.fromhex(
    "7dfef6cb99642e5e26447dd64a448224"
    "ea759af3aaf0c70e0d84387d13"
)
tag = bytes.fromhex("311699c71778094e5e33a6b00c3ff0b7")

plaintext = ChaCha20Poly1305(key).decrypt(
    nonce,
    ciphertext + tag,
    None,
)
print(plaintext.decode())
```

خروجی:

```text
DrWeb2024{T1m3_7o_G3t_5w1F7y}
```

این رشته قالب فلگ چالش را دارد و مهم‌تر از آن، تابع decrypt بدون خطای authentication اجرا می‌شود. در AEAD، اگر کلید، nonce، ciphertext یا tag اشتباه باشد، معمولاً `InvalidTag` دریافت می‌کنیم. موفقیت احراز اصالت، تأیید محکمی برای صحت ثابت‌های استخراج‌شده است.

**فلگ نهایی**

```text
DrWeb2024{T1m3_7o_G3t_5w1F7y}
```

---

## 11. اسکریپت کامل حل

فایل `solve.py` در ریشه‌ی بسته همین مراحل را یک‌جا انجام می‌دهد:

1. seed را می‌گیرد (به‌صورت پیش‌فرض seed پیدا‌شده در چالش).
2. SHA-256 را محاسبه می‌کند.
3. مسیر AES-GCM را باز می‌کند و خروجی decoy را چاپ می‌کند.
4. مسیر ChaCha20-Poly1305 را باز می‌کند و فلگ واقعی را چاپ می‌کند.
5. در صورت شکست احراز اصالت، خطا می‌دهد.

اجرا:

```bash
python3 solve.py
```

خروجی مورد انتظار:

```text
[+] Seed       : NotFlag{from_DrWeb_with_love}
[+] SHA-256 key: c6d6c074e8dbf58a77f40a5180eabbaefdb5cb2c531aa5fe6bdc856304db4dee

[+] AES-GCM plaintext (decoy):
NotFlag{who_the_hell_put_this_one_here?}

[+] ChaCha20-Poly1305 plaintext (real flag):
DrWeb2024{T1m3_7o_G3t_5w1F7y}
```

اگر خواستید seed دیگری را آزمایش کنید:

```bash
python3 solve.py --seed 'candidate-string-here'
```

---

## 12. بازتولید مرحله‌به‌مرحله از ابتدا

این بخش دستورهای لازم را به‌ترتیب کنار هم قرار می‌دهد.

### مرحله 1 — آماده‌سازی محیط

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

### مرحله 2 — استخراج آرشیو

```bash
python3 extract_winzip_aes.py input/SmallMac.zip -o recreated_extraction --password drweb
```

### مرحله 3 — شناسایی executable

```bash
file recreated_extraction/CTF.app/Contents/MacOS/CTF
```

### مرحله 4 — بررسی metadata

```bash
plutil -p recreated_extraction/CTF.app/Contents/Info.plist
```

### مرحله 5 — استخراج رشته‌ها

```bash
strings -a -n 4 recreated_extraction/CTF.app/Contents/MacOS/CTF > strings.txt
grep -E 'NotFlag|DrWeb|[0-9a-f]{24,}' strings.txt
```

### مرحله 6 — بررسی symbolهای CryptoKit

```bash
llvm-objdump --macho --syms recreated_extraction/CTF.app/Contents/MacOS/CTF \
  | grep -E 'CryptoKit|SHA256|ChaC4Poly|AESO3GCM'
```

### مرحله 7 — disassemble کردن بخش کد

```bash
llvm-objdump --macho --disassemble --section=__text \
  recreated_extraction/CTF.app/Contents/MacOS/CTF > disassembly.txt
```

### مرحله 8 — بررسی دو مسیر رمزنگاری

در disassembly به این APIها توجه کنید:

```text
CryptoKit.SHA256
CryptoKit.SymmetricKey
CryptoKit.AES.GCM.SealedBox
CryptoKit.AES.GCM.open
CryptoKit.ChaChaPoly.SealedBox
CryptoKit.ChaChaPoly.open
```

همچنین رشته‌های nonce را در immediateهای x86-64 پیدا کنید:

```text
uint64_const
int128_const
```

### مرحله 9 — محاسبه‌ی کلید و اجرای decrypt

```bash
python3 solve.py
```

### مرحله 10 — ثبت فلگ

```text
DrWeb2024{T1m3_7o_G3t_5w1F7y}
```

---

## 13. خطاهای رایج و نکات فنی

### 13.1. استفاده از unzip نامناسب

اگر `unzip` پیام `need PK compat. v5.1` داد، به‌معنی اشتباه بودن رمز نیست؛ نسخه‌ی ابزار از WinZip AES پشتیبانی نمی‌کند. از 7-Zip یا `extract_winzip_aes.py` استفاده کنید.

### 13.2. اشتباه گرفتن رمز ZIP با کلید برنامه

`drweb` فقط رمز آرشیو است. این مقدار مستقیماً کلید AES-GCM یا ChaCha20-Poly1305 برنامه نیست.

### 13.3. استفاده از SHA-256 hex به‌جای digest باینری

این دو متفاوت‌اند:

```python
hashlib.sha256(seed).digest()     # 32 bytes — درست برای کلید
hashlib.sha256(seed).hexdigest()  # 64 ASCII hex characters — در اینجا نادرست
```

### 13.4. جا انداختن tag

تابع AEAD در کتابخانه‌ی Python مقدار ciphertext و tag را به‌شکل یک آرایه‌ی واحد می‌خواهد:

```python
ciphertext + tag
```

### 13.5. اشتباه گرفتن nonceها

دو nonce متفاوت‌اند:

```text
AES-GCM:            uint64_const
ChaCha20-Poly1305:  int128_const
```

هر دو 12 بایت ASCII هستند. جایگزین کردن آن‌ها باعث خطای authentication می‌شود.

### 13.6. قبول کردن خروجی اول

AES-GCM عمداً یک plaintext معتبر ولی جعلی برمی‌گرداند. پس از decrypt موفق، محتوای plaintext و مسیر الگوریتم دوم را هم بررسی کنید.

### 13.7. اجرای اپلیکیشن ناشناخته

برای این راه‌حل نیازی به اجرای مستقیم برنامه‌ی macOS نبود. تحلیل ایستا و رمزگشایی مستقل در Python کافی بود؛ این روش از اجرای غیرضروری باینری ناشناخته جلوگیری می‌کند.

---

## 14. فهرست فایل‌های بسته‌ی تحویلی

| فایل | توضیح |
|---|---|
| `README.md` | راهنمای سریع و ساختار بسته |
| `writeup.md` | گزارش اصلی و کامل فارسی |
| `solve.py` | رمزگشایی AES-GCM و ChaCha20-Poly1305 |
| `extract_winzip_aes.py` | استخراج WinZip AES-256 با Python |
| `analyze.sh` | اجرای زنجیره‌ی تحلیل ایستا |
| `requirements.txt` | وابستگی Python (`cryptography`) |
| `input/SmallMac.zip` | فایل اصلی چالش |
| `extracted/CTF.app/` | اپلیکیشن استخراج‌شده |
| `evidence/archive_inventory.txt` | موجودی و جزئیات ZIP |
| `evidence/metadata.txt` | نوع فایل، مشخصات اپ و symbolهای رمزنگاری |
| `evidence/relevant_strings.txt` | رشته‌ها و offsetهای مهم |
| `evidence/strings_full.txt` | خروجی کامل `strings` |
| `evidence/crypto_disassembly.txt` | بخش‌های مهم disassembly |
| `evidence/disassembly_full.txt` | disassembly کامل بخش `__text` |
| `evidence/hashes.sha256` | SHA-256 فایل‌های اصلی و اجرایی |

---

## 15. جمع‌بندی

این چالش با باز کردن آرشیو WinZip AES-256، شناسایی باینری Mach-O و تحلیل ایستای وابستگی‌های CryptoKit حل می‌شود. رشته‌های اولیه سرنخ می‌دهند، اما صرفاً پیدا کردن یک رشته‌ی شبیه فلگ کافی نیست. برنامه دو مسیر AEAD دارد: مسیر AES-GCM خروجی `NotFlag{...}` را تولید می‌کند و مسیر ChaCha20-Poly1305 فلگ واقعی را برمی‌گرداند.

کلید از SHA-256 رشته‌ی `NotFlag{from_DrWeb_with_love}` ساخته می‌شود. اعتبارسنجی tag در هر دو الگوریتم موفق است؛ بنابراین هم خروجی decoy و هم فلگ واقعی با داده‌های استخراج‌شده قابل بازتولید هستند.

**فلگ نهایی:**

```text
DrWeb2024{T1m3_7o_G3t_5w1F7y}
```
