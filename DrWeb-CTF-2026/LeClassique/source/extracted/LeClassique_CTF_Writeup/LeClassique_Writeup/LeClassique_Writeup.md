# رایتاپ کامل چالش CTF — LeClassique

> **نتیجه نهایی:** `DrWeb2024{5CQ7V4}`  
> **رمز آرشیو اولیه:** `drweb`  
> **نوع چالش:** Android CrackMe / Reverse Engineering / Classical Cryptography  
> **نکته:** این سند به زبان فارسی نوشته شده و دستورات و اسکریپت‌های آن در بسته‌ی همراه قرار دارند.

---

## ۱. خلاصه‌ی حل

چالش با یک آرشیو رمزدار به نام `LeClassique.zip` شروع می‌شود. پس از بازکردن آرشیو با رمز `drweb`، یک فایل اندرویدی به نام `app-release.apk` به دست می‌آید.

بررسی APK نشان می‌دهد که برنامه از Lua و پل ارتباطی LuaJava استفاده می‌کند. وقتی کاربر روی دکمه‌ی بررسی می‌زند، برنامه یک قطعه کد Lua می‌سازد و تابع `check` را از ماژول `import` فراخوانی می‌کند:

```lua
ctf = require('import')
ctf.check('<USER_INPUT>')
```

رشته‌های مهمی که از منطق چالش به دست آمده‌اند با یک **Affine Cipher** رمز شده‌اند. با حل پارامترهای آفین و همچنین اعمال چرخش جداگانه روی رقم‌ها، هم ورودی مورد انتظار و هم قطعات خروجی موفقیت قابل بازیابی هستند.

قطعات خروجی پس از رمزگشایی و اتصال به فلگ زیر می‌رسند:

```text
DrWeb2024{5CQ7V4}
```

---

## ۲. فایل ورودی و شناسایی آرشیو

فایل اولیه‌ی ارائه‌شده:

```text
LeClassique.zip
```

آرشیو از روش **WinZip AES** استفاده می‌کند؛ بنابراین ابزار `unzip` معمولی ممکن است نتواند آن را استخراج کند. اطلاعات ثبت‌شده در هدر ZIP:

| ویژگی | مقدار |
|---|---|
| نام فایل داخل آرشیو | `app-release.apk` |
| روش رمزگذاری ZIP | WinZip AES |
| شناسه‌ی روش ZIP | `99` |
| نسخه‌ی فیلد AES | `2` (AE-2) |
| قدرت AES | 256 بیت |
| روش فشرده‌سازی واقعی | Deflate (`8`) |
| اندازه‌ی داده‌ی فشرده‌شده | 3,727,683 بایت |
| اندازه‌ی فایل استخراج‌شده | 10,154,248 بایت |
| رمز آرشیو | `drweb` |

### ۲.۱. استخراج با 7-Zip

اگر 7-Zip نصب است، می‌توان از دستور زیر استفاده کرد:

```bash
7z x -pdrweb LeClassique.zip -oextracted
```

پس از استخراج، فایل زیر باید وجود داشته باشد:

```text
extracted/app-release.apk
```

### ۲.۲. استخراج با اسکریپت پایتون همراه

در این بسته اسکریپتی برای استخراج WinZip AES قرار داده شده است:

```bash
python3 -m pip install -r requirements.txt

python3 scripts/extract_outer_zip.py \
  challenge/LeClassique.zip \
  --password drweb \
  --output challenge/app-release.apk
```

این اسکریپت مراحل زیر را انجام می‌دهد:

1. هدر ZIP و فیلد اضافه‌ی `0x9901` مربوط به WinZip AES را می‌خواند.
2. طول salt و اندازه‌ی کلید را از قدرت AES تشخیص می‌دهد.
3. با `PBKDF2-HMAC-SHA1` و ۱۰۰۰ تکرار، کلید رمزگذاری، کلید احراز اصالت و password verifier را می‌سازد.
4. password verifier دو بایتی را بررسی می‌کند.
5. تگ احراز اصالت HMAC-SHA1 ده‌بایتی را بررسی می‌کند.
6. داده را با AES-CTR و شمارنده‌ی little-endian رمزگشایی می‌کند.
7. جریان Deflate خام را باز می‌کند و APK را می‌نویسد.

**اعتبارسنجی:** اسکریپت هم password verifier و هم تگ HMAC را با موفقیت بررسی کرد. SHA-256 فایل استخراج‌شده:

```text
f02f18f906e152d0821cb7a1dadfe3fb046dc5b7b74d97488cbed88a0e6e9bfc
```

این hash برای اطمینان از یکسان بودن APK استخراج‌شده با نمونه‌ی تحلیل‌شده استفاده می‌شود.

---

## ۳. بررسی ساختار APK

APK یک ZIP استاندارد است و می‌توان محتوای آن را با ابزارهای معمول فهرست کرد:

```bash
unzip -l challenge/app-release.apk
```

APK شامل ۸۴۷ ورودی است. مهم‌ترین فایل‌ها برای این چالش عبارت‌اند از:

| مسیر | اندازه | کاربرد |
|---|---:|---|
| `AndroidManifest.xml` | 5,284 بایت | اطلاعات بسته و Activity اصلی؛ فایل از نوع Android Binary XML است |
| `classes.dex` | 8,265,924 بایت | کد Dalvik برنامه و منطق فراخوانی Lua |
| `assets/import.lua` | 3,301 بایت | ماژول Lua مورد استفاده‌ی برنامه |
| `lib/armeabi-v7a/libluajava.so` | 154,388 بایت | کتابخانه‌ی Native برای معماری ARMv7 |
| `lib/x86/libluajava.so` | 305,884 بایت | کتابخانه‌ی Native برای معماری x86 |

اطلاعات مهم Manifest و منابع:

- Package: `s.bespalov.androlua`
- Activity اصلی: `s.bespalov.androlua.MainActivity`
- نام نمایشی برنامه: `Crack Me DrWeb2024`
- `versionName`: `1.0`
- `versionCode`: `1`
- حداقل SDK: `28`
- Target SDK: `34`

در کتابخانه‌ی Native عبارت `Lua 5.3.3` و نمادهای مربوط به LuaJava دیده می‌شوند؛ بنابراین مسیر تحلیل باید روی تعامل Java و Lua متمرکز شود.

### ۳.۱. استخراج فایل‌های مهم از APK

برای استخراج فایل Lua و کتابخانه‌ها:

```bash
mkdir -p extracted_apk
cd extracted_apk
unzip ../challenge/app-release.apk \
  assets/import.lua \
  classes.dex \
  lib/armeabi-v7a/libluajava.so \
  lib/x86/libluajava.so \
  AndroidManifest.xml
```

یا با Python:

```python
import zipfile

with zipfile.ZipFile('challenge/app-release.apk') as apk:
    apk.extract('assets/import.lua', 'extracted_apk')
    apk.extract('classes.dex', 'extracted_apk')
```

---

## ۴. تحلیل مسیر اجرای برنامه در DEX

برای پیدا کردن نقطه‌ی ورود منطق CTF، ابتدا رشته‌های DEX را جست‌وجو می‌کنیم:

```bash
strings -a challenge/app-release.apk | grep -F "ctf = require('import')"
```

دستور بالا روی خود APK ممکن است خروجی‌های زیادی بدهد؛ روش دقیق‌تر این است که ابتدا `classes.dex` را استخراج کنیم:

```bash
unzip -p challenge/app-release.apk classes.dex > classes.dex
strings -a classes.dex | grep -F "ctf = require('import')"
```

رشته‌ی مهم پیدا شده در DEX چنین است:

```lua
ctf = require('import')
ctf.check('%s')
```

### ۴.۱. متد `MainActivity.onClick`

در متد `onClick` این اتفاق‌ها رخ می‌دهند:

1. متن واردشده در `EditText` خوانده می‌شود.
2. متن به‌عنوان آرگومان جایگزین `%s` در قطعه کد Lua می‌شود.
3. کد Lua ساخته‌شده به متد `evalLua` فرستاده می‌شود.
4. خروجی اجرای Lua در TextView برنامه نمایش داده می‌شود.

پس تابع اصلی اعتبارسنجی در کد Java/Kotlin نوشته نشده و باید ماژول Lua را بررسی کرد.

### ۴.۲. متد `MainActivity.initLua`

این متد محیط Lua را آماده می‌کند:

- یک `LuaState` می‌سازد.
- کتابخانه‌های استاندارد Lua را باز می‌کند.
- شیء Activity را در محیط Lua در دسترس قرار می‌دهد.
- تابع `print` را به یک JavaFunction متصل می‌کند تا خروجی Lua در رابط کاربری دیده شود.
- یک loader سفارشی را به `package.loaders` اضافه می‌کند.
- مسیر ماژول‌های Lua را تنظیم می‌کند.

### ۴.۳. متد `MainActivity$2.execute`

این JavaFunction نقش loader ماژول را دارد. منطق قابل مشاهده در DEX به‌صورت خلاصه:

1. نام ماژول درخواست‌شده را از Lua دریافت می‌کند.
2. پسوند `.lua` را به نام ماژول اضافه می‌کند.
3. فایل متناظر را از `AssetManager` باز می‌کند.
4. تمام بایت‌های فایل را می‌خواند.
5. بایت‌ها را از طریق `LuaState.LloadBuffer` به Lua می‌دهد.

بنابراین فراخوانی `require('import')` به فایل زیر در APK می‌رسد:

```text
assets/import.lua
```

### ۴.۴. متد `MainActivity$1.execute`

این تابع، خروجی‌های چاپ‌شده از Lua را به رشته تبدیل می‌کند و در خروجی برنامه قرار می‌دهد.

### ۴.۵. متد `evalLua`

این متد رشته‌ی Lua را با `LloadString` بارگذاری و با `pcall` اجرا می‌کند. در نتیجه مسیر کلی اجرای چالش چنین است:

```text
کاربر
  |
  v
MainActivity.onClick
  |
  |-- خواندن ورودی
  |-- ساخت ctf=require('import'); ctf.check(input)
  v
MainActivity.evalLua
  |
  v
Lua require('import')
  |
  v
MainActivity$2.execute
  |
  v
assets/import.lua
  |
  v
ctf.check(input)
  |
  v
print / خروجی برنامه
```

### ۴.۶. بررسی DEX با اسکریپت همراه

برای استخراج string IDها و محل متدهای مهم از DEX:

```bash
python3 scripts/dex_inspect.py classes.dex
```

اسکریپت `dex_inspect.py` یک parser کوچک مبتنی بر کتابخانه‌ی استاندارد Python است؛ disassembler کامل Dalvik نیست، اما string table و محل کد متدهای کلاس‌های زیر را پیدا می‌کند:

- `s.bespalov.androlua.MainActivity`
- `s.bespalov.androlua.MainActivity$1`
- `s.bespalov.androlua.MainActivity$2`

برای تحلیل تعاملی کامل‌تر می‌توان از JADX یا Apktool نیز استفاده کرد:

```bash
jadx -d jadx_out challenge/app-release.apk
apktool d challenge/app-release.apk -o apktool_out
```

---

## ۵. فایل `import.lua` و نکته‌ی بازتولیدپذیری

فایل `assets/import.lua` در APK برابر ۳۳۰۱ بایت است. این فایل در حالت خام، متن Lua خوانا نیست و با امضای استاندارد Lua bytecode یعنی `1B 4C 75 61` نیز شروع نمی‌شود.

در این بسته نسخه‌ی خام آن با نام زیر نگه‌داری شده است:

```text
evidence/import.lua.bin
```

**نکته‌ی دقت فنی:** در تحلیل قبلی یک فرض درباره‌ی XXTEA و کلید انتهایی فایل مطرح شده بود؛ اما در بازبینی مستقل همین artifact نتوانستم آن مرحله را به خروجی معتبر Lua یا Lua bytecode بازتولید کنم. بنابراین برای جلوگیری از درج جزئیات نادرست، در این رایتاپ آن فرض به‌عنوان واقعیت قطعی ارائه نمی‌شود. آنچه در ادامه آمده، لایه‌ی Affine و بازسازی رمز/فلگ است که تبدیل‌های آن با اسکریپت همراه به‌صورت کامل و قابل اجرا بازتولید می‌شود.

به همین دلیل، فایل خام `import.lua` در بسته حفظ شده تا در صورت تمایل بتوان مرحله‌ی بازکردن payload را با ابزار یا نسخه‌ی دیگری از تحلیل ادامه داد. رشته‌های رمز‌شده‌ی مورد استفاده در مرحله‌ی نهایی در فایل `evidence/recovered_strings.txt` ثبت شده‌اند.

---

## ۶. سرنخ چالش و انتخاب رمز کلاسیک

متن سرنخ:

> تعریف از خود نباشه، اینجا همه چیز کلاسیکه.

بخش «همه چیز کلاسیکه» ما را به سمت رمزنگاری کلاسیک می‌برد. در بین رمزهای کلاسیک، ساختار نگاشت حروف و زوج‌های متن/رمز بازیابی‌شده با **Affine Cipher** سازگار است.

در Affine Cipher، هر حرف به عددی در بازه‌ی صفر تا ۲۵ تبدیل می‌شود:

```text
A = 0
B = 1
...
Z = 25
```

فرمول رمزگذاری آفین:

\[
C = (aP+b) \bmod 26
\]

که در آن:

- `P` مقدار عددی حرف اصلی است.
- `C` مقدار عددی حرف رمز‌شده است.
- `a` و `b` کلیدهای رمز هستند.
- برای امکان رمزگشایی باید `gcd(a,26)=1` باشد.

---

## ۷. استخراج کلید Affine

برای پیدا کردن پارامترهای `a` و `b` از یک زوج متن/رمز شناخته‌شده استفاده می‌کنیم:

```text
string  ->  yjnsvw
```

با قرارداد `A=0`:

- `s` مقدار ۱۸ دارد و به `y` با مقدار ۲۴ تبدیل شده است.
- `t` مقدار ۱۹ دارد و به `j` با مقدار ۹ تبدیل شده است.

پس دو معادله داریم:

\[
18a+b \equiv 24 \pmod{26}
\]

\[
19a+b \equiv 9 \pmod{26}
\]

معادله‌ی دوم را از اولی کم می‌کنیم:

\[
a \equiv 9-24 \equiv -15 \equiv 11 \pmod{26}
\]

اکنون `a=11` را در معادله‌ی اول قرار می‌دهیم:

\[
b \equiv 24 - 18(11) \equiv -174 \equiv 8 \pmod{26}
\]

بنابراین فرمول رمزگذاری حروف:

\[
\boxed{E(x)=(11x+8)\bmod 26}
\]

برای رمزگشایی باید معکوس ضربی ۱۱ در پیمانه‌ی ۲۶ را پیدا کنیم. عدد ۱۹ معکوس است، چون:

\[
11\times19=209\equiv1\pmod{26}
\]

پس:

\[
D(y)=19(y-8)\bmod26
\]

و با باز کردن پرانتز:

\[
\boxed{D(y)=(19y+4)\bmod26}
\]

### ۷.۱. کنترل با رشته‌های دیگر

فرمول به‌دست‌آمده با رشته‌های زیر نیز سازگار است:

| متن اصلی | متن رمز‌شده |
|---|---|
| `string` | `yjnsvw` |
| `userdata` | `uyanpiji` |
| `java.lang` | `difi.zivw` |
| `cannot find` | `eivvgj lsvp` |

وجود این تطابق‌ها احتمال تصادفی بودن کلید به‌دست‌آمده را کاهش می‌دهد.

---

## ۸. رمزگشایی رقم‌ها

نکته‌ی مهمی که باعث خطای پاسخ اولیه شد این است که رقم‌ها با الفبای ۲۶ حرفی رمز نشده‌اند. برای رقم‌ها یک انتقال مستقل در پیمانه‌ی ۱۰ وجود دارد.

فرمول رمزگذاری رقم:

\[
C=(P-2)\bmod10
\]

پس فرمول رمزگشایی رقم:

\[
\boxed{P=(C+2)\bmod10}
\]

چند نمونه:

| رقم رمز‌شده | رقم اصلی |
|---:|---:|
| `0` | `2` |
| `1` | `3` |
| `2` | `4` |
| `3` | `5` |
| `4` | `6` |
| `5` | `7` |
| `6` | `8` |
| `7` | `9` |
| `8` | `0` |
| `9` | `1` |

بنابراین هنگام رمزگشایی باید دو عملیات مستقل انجام شود:

- حروف: `D(x) = (19x + 4) mod 26`
- رقم‌ها: `D(d) = (d + 2) mod 10`

علامت‌ها و جداکننده‌ها بدون تغییر باقی می‌مانند.

---

## ۹. بازسازی ورودی تابع `check`

رشته‌ی رمز‌شده‌ی بازیابی‌شده به این شکل گروه‌بندی شده است:

```text
G3GS@LETB@41TA@1FUS@2J67@RJVV@4RLF@6KNK@
```

با اجرای فرمول رمزگشایی حروف و رقم‌ها، هر گروه به شکل زیر تبدیل می‌شود:

| گروه رمز‌شده | گروه رمزگشایی‌شده |
|---|---|
| `G3GS` | `O5OI` |
| `LETB` | `FCBX` |
| `41TA` | `63BE` |
| `1FUS` | `3VUI` |
| `2J67` | `4T89` |
| `RJVV` | `PTNN` |
| `4RLF` | `6PFV` |
| `6KNK` | `8MRM` |

علامت `@` فقط جداکننده‌ی گروه‌هاست و باید هنگام ساخت رشته‌ی نهایی حذف شود.

رشته‌ی بازسازی‌شده:

```text
O5OIFCBX63BE3VUI4T89PTNN6PFV8MRM
```

این مقدار، ورودی بازسازی‌شده برای تابع `ctf.check` است.

---

## ۱۰. استخراج فلگ از خروجی موفقیت

چهار قطعه‌ی خروجی رمز‌شده‌ای که در مسیر موفقیت ثبت شده‌اند:

```text
PnQa@
t080@
2{3EC@
5F2}@
```

هر قطعه را با همان تابع Affine و چرخش رقم‌ها رمزگشایی می‌کنیم.

### قطعه‌ی اول

```text
PnQa@  ->  DrWe@
```

### قطعه‌ی دوم

```text
t080@  ->  b202@
```

توجه کنید که رقم‌های `080` به `202` تبدیل می‌شوند؛ این همان بخشی است که اگر رقم‌ها بدون تغییر باقی بمانند، نتیجه‌ی نهایی اشتباه خواهد شد.

### قطعه‌ی سوم

```text
2{3EC@  ->  4{5CQ@
```

### قطعه‌ی چهارم

```text
5F2}@  ->  7V4}@
```

اکنون جداکننده‌های `@` را حذف و قطعات را به ترتیب به هم متصل می‌کنیم:

```text
DrWe + b202 + 4{5CQ + 7V4}
```

نتیجه:

```text
DrWeb2024{5CQ7V4}
```

این فلگ نهایی توسط کاربر به‌عنوان پاسخ صحیح چالش تأیید شده است.

---

## ۱۱. اسکریپت بازتولید Affine

فایل زیر در بسته قرار دارد:

```text
scripts/affine_decode.py
```

محتوای اصلی آن:

```python
import string

A = 11
B = 8
A_INV = 19


def decrypt_char(ch: str) -> str:
    if ch in string.ascii_uppercase:
        x = ord(ch) - ord("A")
        return chr(ord("A") + ((A_INV * x + 4) % 26))

    if ch in string.ascii_lowercase:
        x = ord(ch) - ord("a")
        return chr(ord("a") + ((A_INV * x + 4) % 26))

    if ch in string.digits:
        return str((int(ch) + 2) % 10)

    return ch


def decrypt(text: str) -> str:
    return "".join(decrypt_char(ch) for ch in text)


password_cipher = "G3GS@LETB@41TA@1FUS@2J67@RJVV@4RLF@6KNK@"
password_plain = decrypt(password_cipher).replace("@", "")

flag_cipher_parts = ["PnQa@", "t080@", "2{3EC@", "5F2}@"]
flag_plain = "".join(decrypt(part).replace("@", "") for part in flag_cipher_parts)

print("Input:", password_plain)
print("Flag :", flag_plain)
```

برای اجرای آن:

```bash
python3 scripts/affine_decode.py
```

خروجی مورد انتظار:

```text
Input: O5OIFCBX63BE3VUI4T89PTNN6PFV8MRM
Flag : DrWeb2024{5CQ7V4}
```

اسکریپت کامل موجود در بسته علاوه بر رمزگشایی، تابع رمزگذاری معکوس را نیز دارد و با assert بررسی می‌کند که تبدیل رفت‌وبرگشت، رشته‌های رمز‌شده‌ی اولیه را بازتولید کند.

---

## ۱۲. اجرای تمام مراحل از ابتدا

از ریشه‌ی پوشه‌ی `LeClassique_Writeup` دستورات زیر را اجرا کنید.

### مرحله ۱ — نصب وابستگی‌ها

```bash
python3 -m pip install -r requirements.txt
```

### مرحله ۲ — استخراج APK از ZIP رمزدار

```bash
python3 scripts/extract_outer_zip.py \
  challenge/LeClassique.zip \
  --password drweb \
  --output /tmp/app-release.apk
```

### مرحله ۳ — بررسی فایل‌های مهم و hashها

```bash
python3 scripts/apk_inventory.py /tmp/app-release.apk
```

### مرحله ۴ — استخراج DEX برای تحلیل دستی

```bash
unzip -p /tmp/app-release.apk classes.dex > /tmp/classes.dex
python3 scripts/dex_inspect.py /tmp/classes.dex
```

### مرحله ۵ — مشاهده‌ی رشته‌ی فراخوانی ماژول

```bash
strings -a /tmp/classes.dex | grep -F "ctf = require('import')"
```

### مرحله ۶ — استخراج فایل Lua خام

```bash
unzip -p /tmp/app-release.apk assets/import.lua > /tmp/import.lua.bin
file /tmp/import.lua.bin
sha256sum /tmp/import.lua.bin
```

### مرحله ۷ — رمزگشایی Affine و ساخت فلگ

```bash
python3 scripts/affine_decode.py
```

---

## ۱۳. ساختار فایل‌های تحویلی

بسته‌ی ZIP همراه رایتاپ، فایل‌ها و کدهای زیر را شامل می‌شود:

```text
LeClassique_Writeup/
├── README.md
├── LeClassique_Writeup.md
├── requirements.txt
│
├── challenge/
│   ├── LeClassique.zip
│   └── app-release.apk
│
├── scripts/
│   ├── extract_outer_zip.py
│   ├── apk_inventory.py
│   ├── dex_inspect.py
│   └── affine_decode.py
│
└── evidence/
    ├── apk_metadata.txt
    ├── dex_inspection.txt
    ├── import.lua.bin
    ├── recovered_strings.txt
    └── bundle_files.sha256
```

### توضیح فایل‌ها

| فایل | توضیح |
|---|---|
| `README.md` | راهنمای سریع استفاده از بسته |
| `LeClassique_Writeup.md` | همین رایتاپ کامل |
| `requirements.txt` | وابستگی Python برای WinZip AES |
| `challenge/LeClassique.zip` | آرشیو اولیه‌ی چالش |
| `challenge/app-release.apk` | APK استخراج‌شده |
| `scripts/extract_outer_zip.py` | پیاده‌سازی استخراج WinZip AES |
| `scripts/apk_inventory.py` | بررسی ساختار و hash فایل‌های مهم APK |
| `scripts/dex_inspect.py` | استخراج رشته‌ها و متدهای مرتبط از DEX |
| `scripts/affine_decode.py` | رمزگشایی Affine، بازسازی ورودی و فلگ |
| `evidence/apk_metadata.txt` | اطلاعات فنی و SHA-256 فایل‌ها |
| `evidence/dex_inspection.txt` | خروجی بررسی string table و متدهای DEX |
| `evidence/import.lua.bin` | فایل خام Lua استخراج‌شده از APK |
| `evidence/recovered_strings.txt` | رشته‌های رمز‌شده و متن‌های رمزگشایی‌شده |

---

## ۱۴. Hashهای مهم برای صحت‌سنجی

```text
Original ZIP:
e119ec9d3a01d0e671ea162ac506d735a32bc2a378c59d4b7082ff808b812a88

Extracted APK:
f02f18f906e152d0821cb7a1dadfe3fb046dc5b7b74d97488cbed88a0e6e9bfc

assets/import.lua:
b4221b58b38527422bcfdedbad9340e49380e9f3428b61a2ce76340a55c2e0ef

classes.dex:
ec9b2897cef9a017901a7203adaad01e49a0f55653761e51e78032832358fc27

lib/x86/libluajava.so:
d197bed533f3527eea7ba8027ffb981b7a955cb5678d52be73a655802f962fd1

lib/armeabi-v7a/libluajava.so:
b8023d78ace6ea5ffac6e19f704f87f21b11e97d76f62406d0f55a1bb161472f
```

---

## ۱۵. جمع‌بندی

مسیر حل چالش به این صورت است:

1. بازکردن آرشیو WinZip AES با رمز `drweb`.
2. استخراج `app-release.apk` و بررسی hash آن.
3. تحلیل Manifest و DEX برای پیدا کردن `MainActivity` و نقطه‌ی اجرای Lua.
4. شناسایی ماژول `assets/import.lua` به‌عنوان ماژول مورد استفاده‌ی `require('import')`.
5. تشخیص خانواده‌ی رمز کلاسیک Affine از روی نگاشت‌های حروف.
6. استخراج کلیدهای `a=11` و `b=8` و معکوس ضربی `19`.
7. رمزگشایی رقم‌ها با انتقال مستقل `+2 mod 10`.
8. بازسازی ورودی تابع `check` و رمزگشایی چهار قطعه‌ی خروجی موفقیت.
9. اتصال قطعات و به‌دست‌آوردن فلگ نهایی.

**فلگ نهایی:**

```text
DrWeb2024{5CQ7V4}
```
