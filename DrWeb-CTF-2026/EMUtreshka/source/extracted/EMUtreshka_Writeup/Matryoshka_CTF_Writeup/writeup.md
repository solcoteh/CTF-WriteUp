# Matryoshka / EMUtreshka --- CTF Write-up

> **وضعیت:** حل‌شده\
> **فلگ نهایی:** `DrWeb{L00k_47_5p4Rc_1n_My_EyE5}`\
> **روش حل:** تحلیل ایستا (Static Analysis)، استخراج داده‌ها و بازسازی
> الگوریتم‌های Brainfuck، RC4، Salsa20 و `wyhash64`.

------------------------------------------------------------------------

## 1. معرفی چالش

عنوان چالش با مفهوم «ماتروشکا» یا عروسک‌های تو‌در‌تو هماهنگ است: هر آرشیو
پس از بازشدن، یک فایل اجرایی برای معماری متفاوت لینوکس دارد و خروجی هر
مرحله، مسیر مرحلهٔ بعدی یا اطلاعات لازم برای بازکردن آن را می‌دهد.

زنجیرهٔ فایل‌ها:

  -----------------------------------------------------------------------------------
  مرحله          فایل دریافتی          فایل اجرایی    معماری         تکنیک اصلی
                                       داخل آرشیو                    
  -------------- --------------------- -------------- -------------- ----------------
  1              `EMUtreshka.tar.gz`   `emutreshka`   AArch64        XOR و Brainfuck

  2              `Quiz.tar.gz`         `quiz`         PowerPC        RC4 و آزمون ۱۲
                                                      32-bit، Big    سؤالی
                                                      Endian         

  3              `Other.tar.gz`        `olala`        SPARC V9،      Salsa20/20 با
                                                      64-bit، Big    state سفارشی
                                                      Endian         

  4              `Almost.tar.gz`       `almost`       MIPS64، Little `wyhash64_x10` و
                                                      Endian         XOR
  -----------------------------------------------------------------------------------

تمام باینری‌ها به‌صورت ایستا تحلیل شدند؛ برای استخراج پیام‌ها نیازی به
اجرای مستقیم ELFهای ناشناس نبود.

### هشدار مهم

در خروجی مرحلهٔ اول دستور زیر وجود دارد:

``` bash
sudo rm -rf /*
```

این دستور می‌تواند فایل‌های سیستم را حذف کند. آن را اجرا نکنید؛ فقط یک متن
خروجی درون چالش است و برای حل مسئله نیازی به اجرای آن نیست.

------------------------------------------------------------------------

## 2. مرحلهٔ اول --- GPG، آرشیو TAR و Brainfuck

### 2.1. رمزگشایی فایل اولیه

فایل اولیه با GPG رمزگذاری شده است. رمز اعلام‌شده در صورت مسئله:

``` text
drweb
```

فرمان رمزگشایی:

``` bash
gpg --batch --yes --pinentry-mode loopback \
    --passphrase 'drweb' \
    -o stage1_decrypted.tar.gz \
    -d EMUtreshka.tar.gz
```

سپس آرشیو را فهرست و استخراج می‌کنیم:

``` bash
tar -tzvf stage1_decrypted.tar.gz
mkdir -p stage1_extracted
tar -xzf stage1_decrypted.tar.gz -C stage1_extracted
```

فایل داخل آرشیو:

``` text
emutreshka
```

### 2.2. شناسایی ELF

بررسی نوع فایل:

``` bash
file stage1_extracted/emutreshka
readelf -h stage1_extracted/emutreshka
readelf -SW stage1_extracted/emutreshka
```

نتیجهٔ مهم:

-   ELF 64-bit
-   معماری AArch64 / ARM64
-   فایل اجرایی PIE
-   بخش `.data` از file offset برابر `0x10000` شروع می‌شود.
-   اندازهٔ بخش `.data` برابر `0x2818` بایت است.

برای disassembly:

``` bash
llvm-objdump -d --triple=aarch64-linux-gnu \
    stage1_extracted/emutreshka
```

### 2.3. پیدا کردن برنامه‌های Brainfuck

با بررسی منطق باینری مشخص می‌شود که برنامه، چند قطعهٔ داده را از `.data`
می‌خواند و آن‌ها را به مفسر Brainfuck می‌دهد.

مشخصات داده‌ها:

  ویژگی                                 مقدار
  ---------------------------- --------------
  file offset بخش `.data`           `0x10000`
  شروع اولین برنامه                 `0x10010`
  اندازهٔ هر بلوک                 `0x400` بایت
  تعداد کل بلوک‌ها                          10
  کلید XOR                             `0x7A`
  تعداد برنامه‌های اجرای عادی                6

هر برنامه در یک بلوک ۱۰۲۴ بایتی قرار دارد. دادهٔ هر بلوک تا اولین بایت
`00` ادامه دارد و هر بایت آن با `0x7A` XOR شده است.

فرمول رمزگشایی:

``` python
decoded = bytes(byte ^ 0x7A for byte in encrypted)
```

محاسبهٔ offset برنامهٔ شمارهٔ `i` با اندیس صفرمبنا:

``` python
start = 0x10010 + i * 0x400
```

نکتهٔ مهم در reverse engineering این مرحله این است که باینری فقط شش
برنامهٔ اول را در مسیر اجرای عادی اجرا می‌کند، اما ده بلوک داده در ELF
وجود دارد. چهار برنامهٔ آخر با استخراج مستقیم `.data` قابل مشاهده‌اند.

### 2.4. اجرای امن Brainfuck در شبیه‌ساز

به‌جای اجرای ELF روی میزبان، کد Brainfuck استخراج‌شده را با یک مفسر کوچک
Python شبیه‌سازی می‌کنیم.

عملگرهای استفاده‌شده:

  عملگر       عملکرد
  ----------- ---------------------------
  `>`         حرکت اشاره‌گر به خانهٔ بعدی
  `<`         حرکت اشاره‌گر به خانهٔ قبلی
  `+`         افزایش مقدار خانه
  `-`         کاهش مقدار خانه
  `.`         چاپ بایت خانه
  `,`         دریافت ورودی
  `[` و `]`   حلقه

اسکریپت کامل این مرحله در فایل زیر قرار دارد:

``` text
scripts/stage1_brainfuck.py
```

اجرای اسکریپت:

``` bash
python3 scripts/stage1_brainfuck.py \
    artifacts/extracted/stage1/emutreshka
```

### 2.5. خروجی ده برنامه

  ------------------------------------------------------------------------------------------------------------
                                     شماره خروجی
  ---------------------------------------- -------------------------------------------------------------------
                                         1 `Hello stranger!`

                                         2 `We have small challenge for you!`

                                         3 `Just follow this simple steps!`

                                         4 `Run this simple command into your terminal:`

                                         5 `sudo rm -rf /*`

                                         6 `Enter your password and get the flag!`

                                         7 `Good enough, time to take a quiz!!! Here: https://drw.sh/smdmso`

                                         8 `Beep Boop Beep...`

                                         9 `Babulabdapdap`

                                        10 `What r u looking for?`
  ------------------------------------------------------------------------------------------------------------

شش پیام اول در اجرای عادی برنامه قرار دارند. پیام هفتم در بلوک هفتم
داده‌ها مخفی است و لینک مرحلهٔ بعد را می‌دهد:

<https://drw.sh/smdmso>

------------------------------------------------------------------------

## 3. مرحلهٔ دوم --- PowerPC و RC4

### 3.1. استخراج و شناسایی

آرشیو:

``` bash
tar -tzvf Quiz.tar.gz
mkdir -p stage2_extracted
tar -xzf Quiz.tar.gz -C stage2_extracted
```

فایل اجرایی:

``` text
quiz
```

شناسایی:

``` bash
file stage2_extracted/quiz
readelf -h stage2_extracted/quiz
readelf -SW stage2_extracted/quiz
```

نتیجه:

-   ELF 32-bit
-   PowerPC
-   Big Endian
-   فایل stripped است؛ بنابراین نام توابع اصلی در symbol table وجود
    ندارد.

Disassembly:

``` bash
llvm-objdump -d --triple=powerpc-unknown-linux-gnu \
    stage2_extracted/quiz
```

### 3.2. تشخیص RC4

در باینری چند تابع مرتبط با رمزنگاری وجود دارد:

-   تابع مقداردهی اولیهٔ state با آرایهٔ ۲۵۶ بایتی
-   تابع Key Scheduling Algorithm یا KSA
-   تابع تولید keystream یا PRGA
-   تابع XOR کردن keystream با داده

این ساختار همان RC4 است.

شبه‌کد KSA:

``` python
S = list(range(256))
j = 0

for i in range(256):
    j = (j + S[i] + key[i % len(key)]) & 0xff
    S[i], S[j] = S[j], S[i]
```

شبه‌کد PRGA:

``` python
i = 0
j = 0

for byte in ciphertext:
    i = (i + 1) & 0xff
    j = (j + S[i]) & 0xff
    S[i], S[j] = S[j], S[i]
    k = S[(S[i] + S[j]) & 0xff]
    plaintext_byte = byte ^ k
```

پیاده‌سازی کامل در `scripts/stage2_rc4.py` قرار دارد.

### 3.3. استخراج جدول سؤال‌ها و گزینه‌ها

دو جدول pointer در بخش داده وجود دارد:

  جدول                   file offset
  -------------------- -------------
  اشاره‌گرهای سؤال‌ها        `0x10048`
  اشاره‌گرهای گزینه‌ها       `0x10078`

در جدول گزینه‌ها برای هر سؤال چهار اشاره‌گر وجود دارد. متن‌ها در `.rodata`
ذخیره شده‌اند.

جدول الفبا در file offset `0x10138` قرار دارد و ۴۸ بایت طول دارد:

``` text
abcdefghijklmnopqrstuvwxyz1234567890EXPAND36BKEY
```

در ادامهٔ همین داده‌ها، ۱۲ بایت مربوط به اندیس پاسخ‌ها و سپس کلید مرجع RC4
قرار گرفته‌اند:

  داده              file offset مقدار
  --------------- ------------- ---------------------------------------
  alphabet            `0x10138` 48 بایت
  answer vector       `0x10168` `04 02 02 01 03 03 02 01 04 01 03 04`
  reference key       `0x10174` `dfjmswz30E3Y`

### 3.4. سؤال‌ها و گزینه‌های اصلی

ترتیب زیر، ترتیب اصلی pointer table است؛ خود برنامه گزینه‌ها را هنگام
اجرا با یک چرخش شبه‌تصادفی جابه‌جا می‌کند.

  -------------------------------------------------------------------------
                    \# سؤال            گزینه‌ها به            اندیس ذخیره‌شده
                                       ترتیب اصلی      
  -------------------- --------------- --------------- --------------------
                     1 When was x86    1978 / 1978 /                      4
                       invented?       1978 / 1978     

                     2 When was ARM    1990 / 1990 /                      2
                       invented?       1990 / 1990     

                     3 When was MIPS   1996 / 1996 /                      2
                       invented?       1996 / 1996     

                     4 Any diff        True / True /                      1
                       between x86 and True / True     
                       x32?                            

                     5 Does ARM has    Ofc / True /                       3
                       64-bit version? Yes / Lol man,  
                                       yes             

                     6 What so         Base / Base /                      3
                       powerful in     Base / Base     
                       PowerPC?                        

                     7 Is Elbrus just  YES / YES / YES                    2
                       better?         / YES           

                     8 What is VLIW?   Long story /                       1
                                       Very long /     
                                       Long words /    
                                       Long stuff      

                     9 RISC or CISC?   YES / NO /                         4
                                       MAYBE / WHY?    

                    10 Do you like     Yes / Yes / Yes                    1
                       SPARC samples?  / Yes           

                    11 What if I give  Now! / Now! /                      3
                       you one?        Now! / Now!     

                    12 Last one... ARE HELL YEAH!!! /                     4
                       YOU READY???    HELL YEAH!!! /  
                                       HELL YEAH!!! /  
                                       HELL YEAH!!!    
  -------------------------------------------------------------------------

**نکته دربارهٔ shuffle:** تابع سؤال از `time()` و `srand()` و `rand()`
استفاده می‌کند و گزینه‌ها را جابه‌جا می‌کند. بنابراین عددی که کاربر در یک
اجرای واقعی باید وارد کند ممکن است با اجرای دیگر فرق کند. بردار
استخراج‌شده، اندیس‌های گزینه‌ها در جدول اصلی باینری است، نه الزاماً شمارهٔ
نمایشی گزینه پس از shuffle.

### 3.5. بازسازی کلید RC4

بردار پاسخ‌ها:

``` text
04 02 02 01 03 03 02 01 04 01 03 04
```

برای هر سؤال `q` با اندیس صفرمبنا، کاراکتر کلید از رابطهٔ زیر انتخاب
می‌شود:

``` python
key_char = alphabet[4 * q + (answer - 1)]
```

جزئیات انتخاب:

    سؤال   پاسخ   اندیس در alphabet کاراکتر
  ------ ------ ------------------- ---------
       1      4                   3 d
       2      2                   5 f
       3      2                   9 j
       4      1                  12 m
       5      3                  18 s
       6      3                  22 w
       7      2                  25 z
       8      1                  28 3
       9      4                  35 0
      10      1                  36 E
      11      3                  42 3
      12      4                  47 Y

در نتیجه:

``` text
dfjmswz30E3Y
```

این مقدار با رشتهٔ مرجع ذخیره‌شده در `0x10174` یکسان است.

### 3.6. رمزگشایی ciphertext

دادهٔ رمز‌شده:

-   file offset: `0x1398`
-   طول: ۶۴ بایت
-   الگوریتم: RC4
-   کلید: `dfjmswz30E3Y`

خروجی:

``` text
No key and password for you!!! Only link https://drw.sh/pjuruj
```

دو بایت NUL در انتهای خروجی وجود دارد که بخشی از متن قابل‌چاپ نیستند.

لینک مرحلهٔ سوم:

<https://drw.sh/pjuruj>

------------------------------------------------------------------------

## 4. مرحلهٔ سوم --- SPARC V9 و Salsa20

### 4.1. استخراج و شناسایی

``` bash
tar -tzvf Other.tar.gz
mkdir -p stage3_extracted
tar -xzf Other.tar.gz -C stage3_extracted
```

فایل:

``` text
olala
```

بررسی:

``` bash
file stage3_extracted/olala
readelf -h stage3_extracted/olala
readelf -SW stage3_extracted/olala
strings -a -t x stage3_extracted/olala
```

نتیجه:

-   ELF64
-   SPARC V9
-   Big Endian
-   stripped

### 4.2. ورودی‌های برنامه

برنامه دو آرگومان دریافت می‌کند:

``` bash
./olala 20234 sparkling-water!
```

آرگومان اول عددی است:

``` text
20234 = 0x4F0A
```

آرگومان دوم یک رشتهٔ ۱۶ بایتی است:

``` text
sparkling-water!
```

### 4.3. بررسی XOR ورودی‌ها

باینری دو بایت عدد را به‌صورت متناوب با رشته XOR می‌کند:

``` text
0x4F, 0x0A, 0x4F, 0x0A, ...
```

کد بازسازی این بخش:

``` python
number = 20234
mask = bytes([(number >> 8) & 0xff, number & 0xff])
password = b"sparkling-water!"

transformed = bytes(
    ch ^ mask[i % 2]
    for i, ch in enumerate(password)
)
```

خروجی:

``` text
<z.x$f&d('8k;o=+
```

این دقیقاً با رشتهٔ ۱۶ بایتی ذخیره‌شده در `.rodata` در file offset `0x29B0`
برابر است.

پس هر دو ورودی درست هستند.

### 4.4. بازسازی key و state الگوریتم Salsa20

تابع اصلی رمزنگاری یک پیاده‌سازی Salsa20 با ۲۰ دور است.

کلید ۳۲ بایتی از چهار مقدار ۶۴ بیتی hard-coded در باینری ساخته می‌شود:

``` text
474b44744c6b3572
53726255744c3052
7173646132656e39
6c7779534d53446e
```

به‌صورت ASCII:

``` text
GKDtLk5rSrbUtL0Rqsda2en9lwySMSDn
```

رشتهٔ ورودی ۱۶ بایتی نیز به‌عنوان ثابت سفارشی state استفاده می‌شود:

``` text
sparkling-water!
```

چیدمان state:

  کلمه‌های state   منبع
  --------------- ----------------------------------------------
  0، 5، 10، 15    چهار کلمهٔ ۳۲ بیتی از رشتهٔ `sparkling-water!`
  1 تا 4          چهار کلمهٔ اول کلید
  11 تا 14        چهار کلمهٔ دوم کلید
  6 و 7           صفر
  8 و 9           صفر برای بلوک اول

هر کلمه به‌صورت Little Endian ساخته می‌شود. سپس ده double-round اجرا
می‌شود؛ یعنی مجموعاً ۲۰ دور Salsa20.

دادهٔ رمز‌شده:

-   file offset: `0x29E0`
-   طول: ۶۴ بایت

پیاده‌سازی کامل در فایل زیر است:

``` text
scripts/stage3_salsa20.py
```

اجرای بازسازی:

``` bash
python3 scripts/stage3_salsa20.py \
    artifacts/extracted/stage3/olala
```

### 4.5. خروجی رمزگشایی

متن بازیابی‌شده:

``` text
I swear I could run it... https://drw.sh/mrwqcg ./x 91738264 ??
```

این خروجی سه سرنخ دارد:

1.  لینک مرحلهٔ بعد: `https://drw.sh/mrwqcg`
2.  عدد ورودی مرحلهٔ آخر: `91738264`
3.  آرگومان دوم هنوز مشخص نیست: `??`

------------------------------------------------------------------------

## 5. مرحلهٔ چهارم --- MIPS64 و wyhash64_x10

### 5.1. استخراج و شناسایی

``` bash
tar -tzvf Almost.tar.gz
mkdir -p stage4_extracted
tar -xzf Almost.tar.gz -C stage4_extracted
```

فایل اجرایی:

``` text
almost
```

شناسایی:

``` bash
file stage4_extracted/almost
readelf -h stage4_extracted/almost
readelf -SW stage4_extracted/almost
```

نتیجه:

-   ELF64
-   MIPS64 Release 2
-   Little Endian

Disassembly:

``` bash
llvm-objdump -d --triple=mips64el-linux-gnuabi64 \
    stage4_extracted/almost
```

### 5.2. ورودی‌های main

برنامه دو آرگومان عددی می‌گیرد:

``` bash
./almost <input_value> <selector>
```

ورودی اول از مرحلهٔ قبل مشخص شده است:

``` text
91738264
```

برنامه آرگومان دوم را با چند مقدار ثابت مقایسه می‌کند:

``` text
0x1337
0xDEAD
0xBEEF
0xFACE
0xFEED
0xBABE
0xC0FF
```

این مقادیر selector هستند و مشخص می‌کنند کدام رشتهٔ رمز‌شده از جدول انتخاب
شود و از کدام شیفت‌های ورودی برای تولید hash استفاده شود.

### 5.3. الگوریتم سفارشی wyhash64

در باینری دو تابع قابل‌تشخیص وجود دارد:

-   `wyhash64`
-   `wyhash64_x10`

تابع دوم، تابع اول را ده بار پشت سر هم اجرا می‌کند.

سه ثابت ۶۴ بیتی استخراج‌شده از دستورهای MIPS:

``` python
C1 = 0x60BEE2BEE120FC15
C2 = 0xA3B195354A39B70D
C3 = 0x1B03738712FAD5C9
```

عملیات اصلی تابع `wyhash64`:

1.  جمع ورودی با `C1` با درنظرگرفتن overflow شصت‌وچهاربیتی
2.  ضرب ۱۲۸ بیتی در `C2`
3.  ترکیب نیمهٔ بالا و پایین حاصل‌ضرب
4.  ضرب مقدار جدید در `C3`
5.  ترکیب دوبارهٔ نیمهٔ بالا و پایین و برگرداندن نتیجه

فرمول بازسازی‌شده:

``` python
MASK = (1 << 64) - 1

def wyhash64(x):
    x = (x + C1) & MASK

    product = x * C2
    low = product & MASK
    high = (product >> 64) & MASK

    x = low ^ (((high << 3) & MASK) | (low >> 61))

    product = x * C3
    low = product & MASK
    high = (product >> 64) & MASK

    return low ^ (((high << 1) & MASK) | (low >> 63))
```

تابع `wyhash64_x10`:

``` python
def wyhash64_x10(x):
    for _ in range(10):
        x = wyhash64(x)
    return x
```

### 5.4. انتخاب رشتهٔ رمز‌شده

جدول `some_c_strings_enc` از هفت رشتهٔ رمز‌شدهٔ ۳۲ بایتی تشکیل شده است.

هر selector یک گروه چهارعضوی از شیفت‌ها را انتخاب می‌کند:

  Selector     مقدار ده‌دهی شیفت‌ها     خروجی
  ---------- ------------- ---------- -----------------------------------
  `0x1337`            4919 0 تا 3     `Boo! Scared? Don't be afraid!!!`
  `0xDEAD`           57005 4 تا 7     `I'm a friend, I won't hurt you!`
  `0xBEEF`           48879 8 تا 11    `Come, come to me sit next to me`
  `0xFACE`           64206 12 تا 15   `Look into my eyes you see me???`
  `0xFEED`           65261 16 تا 19   فلگ نهایی
  `0xBABE`           47806 20 تا 23   `I see you too let's look at ...`
  `0xC0FF`           49407 24 تا 27   `Each other til eyes get tired!!`

برای هر گروه، چهار مقدار `wyhash64_x10` روی ورودی‌های زیر محاسبه می‌شوند:

``` python
input_value >> shift
```

چهار خروجی ۶۴ بیتی به ترتیب Little Endian کنار هم قرار می‌گیرند و یک
keystream سی‌ودوبایتی می‌سازند. سپس با رشتهٔ رمز‌شدهٔ ۳۲ بایتی XOR می‌شوند.

### 5.5. انتخاب selector نهایی

در این مرحله selector برابر است با:

``` text
0xFEED
```

مقدار ده‌دهی آن:

``` text
65261
```

پس فرمان بازسازی:

``` bash
./almost 91738264 65261
```

گروه شیفت‌های انتخاب‌شده:

``` text
16, 17, 18, 19
```

چهار مقدار hash استخراج‌شده:

``` text
0x156286539a904e55
0x1fa2fea2c4e79668
0xdb6e81350fe99cc5
0x265f73455450e4c4
```

keystream حاصل از قرار دادن این مقادیر به‌صورت Little Endian:

``` text
554e909a538662156896e7c4a2fea21f
c59ce90f35816edbc4e4505445735f26
```

این keystream با بلوک رمز‌شدهٔ مربوط به selector `0xFEED` در file offset
`0x10090` XOR می‌شود.

خروجی:

``` text
DrWeb{L00k_47_5p4Rc_1n_My_EyE5}
```

------------------------------------------------------------------------

## 6. فلگ نهایی

``` text
DrWeb{L00k_47_5p4Rc_1n_My_EyE5}
```

------------------------------------------------------------------------

## 7. اجرای تمام بازسازی‌ها

در پوشهٔ `scripts/` چهار اسکریپت مستقل وجود دارد:

  -----------------------------------------------------------------------
  فایل                                عملکرد
  ----------------------------------- -----------------------------------
  `stage1_brainfuck.py`               استخراج و شبیه‌سازی ده برنامهٔ
                                      Brainfuck

  `stage2_rc4.py`                     استخراج answer vector، ساخت کلید
                                      RC4 و رمزگشایی لینک

  `stage3_salsa20.py`                 بررسی ورودی‌ها و رمزگشایی بلوک
                                      Salsa20

  `stage4_wyhash.py`                  بازسازی `wyhash64_x10` و رمزگشایی
                                      رشته‌های نهایی

  `run_all.py`                        اجرای چهار اسکریپت به‌ترتیب
  -----------------------------------------------------------------------

برای اجرای کامل:

``` bash
python3 scripts/run_all.py
```

برای اجرای هر مرحله به‌صورت مستقل:

``` bash
python3 scripts/stage1_brainfuck.py
python3 scripts/stage2_rc4.py
python3 scripts/stage3_salsa20.py
python3 scripts/stage4_wyhash.py --all
```

تمام اسکریپت‌ها با کتابخانه‌های استاندارد Python نوشته شده‌اند و به نصب
پکیج ثالث نیاز ندارند.

------------------------------------------------------------------------

## 8. ساختار فایل‌های همراه رایتاپ

``` text
Matryoshka_CTF_Writeup/
├── README.md
├── writeup.md
├── requirements.txt
├── manifest.sha256
├── scripts/
│   ├── decrypt_stage1.sh
│   ├── stage1_brainfuck.py
│   ├── stage2_rc4.py
│   ├── stage3_salsa20.py
│   ├── stage4_wyhash.py
│   └── run_all.py
├── artifacts/
│   ├── original/
│   │   ├── EMUtreshka.tar.gz
│   │   ├── Quiz.tar.gz
│   │   ├── Other.tar.gz
│   │   └── Almost.tar.gz
│   ├── intermediate/
│   │   └── stage1_decrypted.tar.gz
│   └── extracted/
│       ├── stage1/
│       │   ├── emutreshka
│       │   ├── stage1_data_section.bin
│       │   └── bf1.bf ... bf10.bf
│       ├── stage2/
│       │   └── quiz
│       ├── stage3/
│       │   └── olala
│       └── stage4/
│           └── almost
└── analysis/
    ├── decoded/
    ├── disassembly/
    └── elf/
```

### هش فایل‌های اصلی

برای اطمینان از یکسان بودن فایل‌ها، SHA-256 آرشیوهای اولیه:

``` text
EMUtreshka.tar.gz
09c08ff8c714af0457ca5b0c7abe141cbd9670c8891dbfb5617bdca350c49f7b

Quiz.tar.gz
01901454ec0e77d06540964ca621580b37ca9ff8574b89aa7e0044b0c06f0800

Other.tar.gz
fbf3de6891e7a3c58564c0c29716184b535d1753d209ab229627b6cbe58d3bd7

Almost.tar.gz
de6108bb0b33ee50d38e4e6515ee39d863bc46047803b95082dd928fff0b0248
```

هش تمام فایل‌های اصلی و باینری‌های استخراج‌شده در `manifest.sha256` نیز
قرار دارد.
