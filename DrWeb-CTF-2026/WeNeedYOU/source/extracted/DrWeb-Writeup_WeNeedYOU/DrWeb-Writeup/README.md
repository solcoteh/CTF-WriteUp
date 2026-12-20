# Dr.Web — WeNeedYOU CTF Writeup

> **وضعیت:** حل‌شده و بازتولیدشده از روی فایل اصلی چالش  
> **قالب فلگ:** `DrWeb2024{...}`  
> **رمز آرشیو ورودی:** `drweb`

این Writeup مراحل حل را از آرشیو رمزدار اولیه تا استخراج فلگ توضیح می‌دهد. همه اسکریپت‌های موردنیاز، فایل APK استخراج‌شده، دیتابیس خام، دیتابیس بازسازی‌شده، کلید مؤثر و فایل‌های تحلیل در همین بسته قرار دارند.

## 1. نتیجه نهایی

```text
DrWeb2024{oJ8skYbyMfE7k8TpfTYg17BcfeBNdABViTeDPGDN2vs}
```

فلگ از اتصال مستقیم چهار مقدار دیتابیس ساخته شده است؛ بین چهار بخش هیچ جداکننده اضافه‌ای قرار نمی‌گیرد.

---

## 2. محتویات آرشیو اولیه

فایل ورودی `input/WeNeedYOU.zip` یک آرشیو تک‌فایلی است که `quiz.apk` را در خود دارد. رمز آرشیو `drweb` است.

بررسی Header آرشیو نشان می‌دهد که این ZIP از **WinZip AES** استفاده می‌کند:

| ویژگی | مقدار |
|---|---|
| تعداد Entry | 1 |
| نام Entry | `quiz.apk` |
| ZIP compression method | `99` (WinZip AES) |
| AES strength | `3` = AES-256 |
| روش فشرده‌سازی واقعی | `8` = DEFLATE |
| PBKDF2 | PBKDF2-HMAC-SHA1، تعداد 1000 دور |
| Salt | 16 بایت |
| Password verifier | 2 بایت |
| Authentication code | 10 بایت HMAC-SHA1 |

### 2.1 استخراج APK

اسکریپت `scripts/extract_winzip_aes.py` این مراحل را انجام می‌دهد:

1. Local File Header آرشیو را می‌خواند.
2. Extra Field با شناسه `0x9901` را پیدا می‌کند.
3. با رمز `drweb` و Salt موجود، کلیدهای AES و HMAC را با PBKDF2-HMAC-SHA1 می‌سازد.
4. Password verifier و HMAC را بررسی می‌کند تا رمز و صحت داده تأیید شوند.
5. داده را با WinZip AES-CTR رمزگشایی می‌کند. شمارنده ۳۲ بیتی به‌صورت Little Endian و از عدد 1 شروع می‌شود.
6. جریان DEFLATE خام را باز می‌کند و `quiz.apk` را می‌نویسد.

دستور:

```bash
python3 scripts/extract_winzip_aes.py input/WeNeedYOU.zip drweb -o input/quiz.apk
```

خروجی استخراج‌شده:

- حجم: `12,070,297` بایت
- SHA-256: `003a8b0924bd5c5277588206d70d8e1e82329dabde14595b6d065af21e467032`

اسکریپت برای ساختار همین آرشیو تک‌فایلی نوشته شده و یک ابزار عمومی برای تمام انواع ZIP نیست.

---

## 3. شناسایی APK و مسیر تحلیل

APK شامل دو DEX، فایل‌های Asset و چند کتابخانه Native برای ABIهای مختلف است.

موارد مهم:

| فایل / مورد | کاربرد در تحلیل |
|---|---|
| `classes.dex` | کد اصلی و کلاس‌های اپلیکیشن |
| `classes2.dex` | کلاس‌های کمکی، Receiverها و راهنمای مخفی |
| `assets/wtf1.db` | دیتابیس فشرده/رمزشده‌ای که باید بازسازی شود |
| `lib/arm64-v8a/liblastLib.so` | پیاده‌سازی Native متد `MyReceiver3.StartKek` |
| `lib/arm64-v8a/libsandwitchLib.so` | مرحله Native مربوط به `MyReceiver.vseyKuchke` |
| `lib/arm64-v8a/libTobi_King_tsigan.so` | مرحله Native مربوط به `MyReceiver2.smackThat_aLoliMou` |
| `lib/arm64-v8a/libKakyatoNeLaitovaia.so` | توابع JNI و نام‌گشایی کمکی Receiverها |
| `lib/arm64-v8a/liblaitovayaLiba.so` | توابع Native مربوط به Quiz |
| `lib/arm64-v8a/liblaitovaya_esho.so` | توابع کمکی Native کلاس obfuscated |
| `lib/arm64-v8a/libkekovaya.so` | توابع Native کلاس `Helper` |

نام Package از Descriptorهای DEX برابر است با:

```text
com.example.myapplication
```

برای این حل از نسخه `arm64-v8a` برای خواندن اسمبلی استفاده شده است. APK نسخه‌های `armeabi-v7a`، `x86` و `x86_64` را نیز دارد.

### 3.1 چرا باید سراغ Native برویم؟

در DEX چند Receiver با نام‌های مبهم و متدهای Native وجود دارد. کد Java نام کلاس و متد مقصد را با Reflection به دست می‌آورد؛ بنابراین نام متد واقعی همیشه به‌صورت مستقیم در فراخوانی Java دیده نمی‌شود.

زنجیره مهم Receiverها چنین است:

```text
PrybilGodzhiSatoru
    |
    v
MyReceiver.onReceive()
    |
    | vseyKuchke([B)
    | libsandwitchLib.so
    | Broadcast: AltushkiSgosUslug
    v
MyReceiver2.onReceive()
    |
    | smackThat_aLoliMou([B)
    | libTobi_King_tsigan.so
    | Broadcast: DialogiTarantino
    v
MyReceiver3.onReceive()
    |
    | StartKek([B)[B
    | liblastLib.so
    v
getFilesDir()/outBd.db
```

شواهد این زنجیره در `analysis/receiver_chain.md` آمده است. دو مرحله اول داده بایتی را تغییر می‌دهند و با Broadcast به Receiver بعدی می‌فرستند. مرحله آخر دیتابیس را از Asset می‌خواند، آن را بازسازی می‌کند و خروجی را در مسیر خصوصی فایل‌های اپ ذخیره می‌کند.

---

## 4. استخراج راهنمای مخفی از DEX

یکی از Activityها متدی به نام زیر دارد:

```text
com.example.myapplication.UnusedActivity.setStringText()
```

این متد متن راهنما را به‌صورت String معمولی نگه نمی‌دارد؛ یک آرایه بایت را با دستور DEX به نام `fill-array-data` می‌سازد و سپس آن را با UTF-8 به String تبدیل می‌کند.

در نسخه APK این چالش، Code Item متد در `classes2.dex` در Offset برابر `0x187ebc` قرار دارد و Payload آرایه 799 بایت است.

برای استخراج خودکار متن، اسکریپت زیر DEX را Parse می‌کند، متد را با نام کلاس و متد پیدا می‌کند و Payload دستور `fill-array-data` را می‌خواند:

```bash
python3 scripts/extract_hidden_hint.py input/quiz.apk -o analysis/hidden_hint_ru.txt
```

### 4.1 متن اصلی روسی

```text
Здорово!

Теперь попробуй найти базу данных "outBd.db" в файлах приложения (data/data/../files/)

Флаг склеивается из четырёх значений столбцов таблицы.

Из первого столбца (colomn1) нужно взять строку с №90.

Цифра в конце первой части флага - номер строки следующего столбца.

Для вычисления каждого последующего номера строки нужно брать Decimal Ascii значение последнего символа (например 'z' == 122, следовательно из следующего столбца нужно взять строку 122 и т.д.)
```

### 4.2 ترجمه فارسی

راهنما می‌گوید:

1. دیتابیس `outBd.db` را در پوشه فایل‌های خصوصی اپلیکیشن پیدا کن.
2. فلگ از اتصال چهار مقدار از چهار ستون جدول ساخته می‌شود.
3. مقدار اول از ستون `colomn1` و ردیف شماره 90 انتخاب می‌شود.
4. شماره ردیف بعدی از عدد انتهای بخش قبلی به دست می‌آید.
5. برای بخش‌های بعدی، مقدار Decimal ASCII آخرین کاراکتر بخش قبلی، شماره ردیف بعدی است؛ برای مثال `z` برابر 122 است.

ترجمه کامل و توضیح ابهام جمله مربوط به پسوند عددی در `analysis/hidden_hint_fa.md` قرار دارد.

---

## 5. تحلیل Native: بازسازی `outBd.db`

### 5.1 پیدا کردن متد نهایی

در `liblastLib.so` تابع JNI زیر وجود دارد:

```text
Java_com_example_myapplication_MyReceiver3_StartKek
```

این تابع در اسمبلی `arm64-v8a` در Offset `0x1f2a0` قرار دارد. کد آن با JNI به Asset Manager دسترسی می‌گیرد و Asset زیر را باز می‌کند:

```text
wtf1.db
```

سپس بایت‌های فایل را می‌خواند و تابع داخلی در Offset `0x1eef0` را فراخوانی می‌کند. آرایه بایتی که به `StartKek` داده شده، کلید XOR است.

فایل‌های اسمبلی مرتبط در این مسیرها قرار دارند:

- `analysis/liblastLib_StartKek.asm`
- `analysis/liblastLib_transform_helper.asm`

### 5.2 الگوریتم XOR دوره‌ای

در تابع داخلی، حلقه اصلی این عملیات را انجام می‌دهد:

```asm
and     x9, x8, #0x3f
ldrb    w10, [x24, x8]
ldrb    w9, [x21, x9]
eor     w9, w9, w10
strb    w9, [x24, x8]
```

معنی آن:

- `x8` اندیس بایت فعلی فایل است.
- `x9 = x8 & 0x3f` یعنی اندیس کلید در بازه 0 تا 63 می‌چرخد.
- بایت فایل با بایت کلید XOR می‌شود.

پس کلید 64 بایت است و برای تمام فایل به شکل زیر تکرار می‌شود:

\[
P_i = C_i \oplus K_{i \bmod 64}
\]

که در آن `C` داده Asset، `K` کلید و `P` داده پس از XOR است.

### 5.3 بازسازی بخش‌های صفرشده

تابع Native فقط XOR نمی‌کند. بعد از آن، دو بافر صفرشده با `memset` می‌سازد:

| مقدار اسمبلی | ده‌دهی | توضیح |
|---|---:|---|
| `0x70` | 112 | انتهای بخش اول فایل |
| `0x1120` | 4384 | طول بخش دوم |
| `0x1190` | 4496 | Offset شروع بخش سوم |
| `0xe80` | 3712 | طول بافر صفر اول |
| `0xfd0` | 4048 | طول بافر صفر دوم |

خروجی Native به این شکل ساخته می‌شود:

```python
restored = (
    xored[:0x70]
    + b"\x00" * 0xE80
    + xored[0x70:0x1190]
    + b"\x00" * 0xFD0
    + xored[0x1190:]
)
```

حجم Asset خام `20,912` بایت است. دو بخش صفرشده در مجموع `7,760` بایت اضافه می‌کنند:

\[
20,912 + 3,712 + 4,048 = 28,672
\]

حجم نهایی `28,672` بایت، یعنی دقیقاً 7 صفحه 4096 بایتی SQLite است.

### 5.4 به دست آوردن کلید بدون اجرای زنجیره Broadcast

در حالت عادی کلید به‌صورت آرایه بایت از زنجیره Receiverها به `StartKek` می‌رسد. اما برای حل استاتیک، نیازی نیست تمام مراحل تولید آن آرایه را اجرا کنیم.

دیتابیس خروجی یک SQLite معتبر است و 64 بایت اول هدر SQLite قابل پیش‌بینی است. هدر با این رشته آغاز می‌شود:

```text
SQLite format 3\0
```

در این نمونه، Page Size برابر `4096` است و فیلدهای ابتدایی هدر نیز مشخص‌اند. 64 بایت اول هدر شناخته‌شده در اسکریپت قرار دارد:

```text
53514c69746520666f726d6174203300100001010040202000000006000000070000000000000000000000010000000400000000000000000000000100000000
```

از آنجا که:

\[
P = C \oplus K
\]

و XOR دو طرف با `C` می‌دهد:

\[
K = C \oplus P
\]

می‌توان کلید 64 بایتی را از 64 بایت اول `wtf1.db` و هدر شناخته‌شده SQLite بازیابی کرد.

کلید مؤثر به‌دست‌آمده:

```text
daa45969ab30b942d9a45930b930b90a6973bf30b950f93dabe4d950f9107978a933bf50f9d0f978a9e4d9d0f9d0f95befe4d9d0f970b929abf3bf70b970b970
```

> فاصله ابتدای خط بالا صرفاً برای خوانایی Markdown است؛ مقدار واقعی از فایل `output/effective_key.bin` خوانده شود.

SHA-256 کلید:

```text
0695e52bf89994cff82d6f28f6498d711f96b0749792308130aaaca5a8323ade
```

این روش یک **Known-Plaintext Recovery** است؛ به جای حدس‌زدن کلید یا اجرای اپ روی Emulator، از ساختار شناخته‌شده SQLite استفاده می‌کند.

### 5.5 اجرای اسکریپت بازسازی

```bash
python3 scripts/rebuild_outbd.py input/quiz.apk \
    -o output/outBd.db \
    --key-output output/effective_key.bin
```

اسکریپت:

1. `assets/wtf1.db` را از APK می‌خواند.
2. کلید XOR 64 بایتی را از هدر SQLite به دست می‌آورد.
3. XOR دوره‌ای را اجرا می‌کند.
4. دو ناحیه صفرشده را در Offsetهای مشخص‌شده بازمی‌گرداند.
5. دیتابیس خروجی را با SQLite باز می‌کند و `PRAGMA integrity_check` را اجرا می‌کند.

نتیجه:

```text
SQLite integrity_check: ok
random_table records: 256
```

خروجی ساخته‌شده با دیتابیس نهایی بسته از نظر بایت‌به‌بایت یکسان است.

---

## 6. بررسی دیتابیس

دیتابیس بازسازی‌شده شامل جدول اصلی زیر است:

```sql
CREATE TABLE random_table (
    idCol INTEGER PRIMARY KEY AUTOINCREMENT,
    column1 TEXT,
    column2 TEXT,
    column3 TEXT,
    column4 TEXT
);
```

تعداد رکوردها: `256`

برای مشاهده ساختار و رکوردها:

```bash
sqlite3 output/outBd.db
```

سپس:

```sql
.tables
.schema random_table
SELECT COUNT(*) FROM random_table;
SELECT * FROM random_table WHERE idCol IN (90, 24, 121, 66);
```

نکته: در متن روسی نام ستون اول به‌شکل `colomn1` نوشته شده، اما نام واقعی ستون در دیتابیس `column1` است.

---

## 7. استخراج زنجیره فلگ

### مرحله 1 — مقدار ثابت راهنما

راهنمای مخفی صراحتاً می‌گوید از ستون اول و ردیف 90 شروع کنیم:

```sql
SELECT column1 FROM random_table WHERE idCol = 90;
```

نتیجه:

```text
DrWeb2024
```

### مرحله 2 — انتخاب ردیف ستون دوم

پسوند عددی قابل استفاده از بخش اول `24` است؛ یعنی دو رقم انتهایی `2024`.

```sql
SELECT column2 FROM random_table WHERE idCol = 24;
```

نتیجه:

```text
{oJ8skYby
```

آخرین کاراکتر این بخش `y` است:

```python
ord('y') == 121
```

### مرحله 3 — انتخاب ردیف ستون سوم

از مقدار Decimal ASCII کاراکتر `y` استفاده می‌کنیم:

```sql
SELECT column3 FROM random_table WHERE idCol = 121;
```

نتیجه:

```text
MfE7k8TpfTYg17B
```

آخرین کاراکتر این بخش `B` است:

```python
ord('B') == 66
```

### مرحله 4 — انتخاب ردیف ستون چهارم

```sql
SELECT column4 FROM random_table WHERE idCol = 66;
```

نتیجه:

```text
cfeBNdABViTeDPGDN2vs}
```

این بخش با `}` تمام می‌شود؛ پس زنجیره کامل شده است.

### جدول خلاصه

| ترتیب | ستون | `idCol` | مقدار | کاراکتر انتهایی / مرحله بعد |
|---:|---|---:|---|---|
| 1 | `column1` | 90 | `DrWeb2024` | پسوند `24` |
| 2 | `column2` | 24 | `{oJ8skYby` | `y` → ASCII 121 |
| 3 | `column3` | 121 | `MfE7k8TpfTYg17B` | `B` → ASCII 66 |
| 4 | `column4` | 66 | `cfeBNdABViTeDPGDN2vs}` | پایان `}` |

اتصال بدون هیچ کاراکتر اضافه:

```text
DrWeb2024 + {oJ8skYby + MfE7k8TpfTYg17B + cfeBNdABViTeDPGDN2vs}
```

فلگ:

```text
DrWeb2024{oJ8skYbyMfE7k8TpfTYg17BcfeBNdABViTeDPGDN2vs}
```

---

## 8. چرا مسیر `4 → 87 → 107` اشتباه بود؟

اگر از `DrWeb2024` فقط آخرین رقم `4` را برداریم، مقدار ردیف 4 ستون دوم به دست می‌آید:

```text
6u(zYST0MW
```

آخرین کاراکتر آن `W` است و مقدار ASCII آن 87 می‌شود. در ادامه ردیف 87 ستون سوم و سپس ردیف 107 ستون چهارم چنین داده‌هایی می‌دهند:

```text
column3 / 87  -> tb0zY)G_ypCFHKk
column4 / 107 -> O@@Udy_oa7n1#Va%lY_K
```

این زنجیره با آکولاد باز و بسته قالب مورد انتظار کامل نمی‌شود. در مقابل، استفاده از پسوند دو رقمی `24` به مقدار ستون دوم با `{` می‌رسد و در انتها ستون چهارم با `}` تمام می‌شود. این دو نشانه، همراه با منطق ASCII در دو مرحله بعد، مسیر صحیح را تأیید می‌کنند.

---

## 9. اجرای کامل از ابتدا تا انتها

### پیش‌نیازها

- Python 3.10 یا جدیدتر
- نصب وابستگی‌ها:

```bash
python3 -m pip install -r requirements.txt
```

### اجرای خودکار در Linux / macOS

از پوشه اصلی بسته:

```bash
./run_all.sh
```

### اجرای دستی

```bash
# 1) بازکردن آرشیو WinZip AES و استخراج APK
python3 scripts/extract_winzip_aes.py input/WeNeedYOU.zip drweb -o input/quiz.apk

# 2) استخراج متن راهنمای مخفی از classes2.dex
python3 scripts/extract_hidden_hint.py input/quiz.apk -o analysis/hidden_hint_ru.txt

# 3) بازسازی دیتابیس و ذخیره کلید XOR
python3 scripts/rebuild_outbd.py input/quiz.apk -o output/outBd.db --key-output output/effective_key.bin

# 4) استخراج فلگ از دیتابیس
python3 scripts/solve_flag.py output/outBd.db
```

### استفاده از دیتابیس با SQLite CLI

```bash
sqlite3 output/outBd.db
```

```sql
PRAGMA integrity_check;
SELECT idCol, column1, column2, column3, column4
FROM random_table
WHERE idCol IN (90, 24, 121, 66);
```

---

## 10. فهرست فایل‌های این بسته

```text
DrWeb-Writeup/
├── README.md
├── requirements.txt
├── run_all.sh
├── input/
│   ├── WeNeedYOU.zip             # آرشیو اولیه، رمز: drweb
│   ├── quiz.apk                  # APK استخراج‌شده
│   ├── wtf1.db                   # Asset خام از APK
│   ├── 1370173236_62979761.png   # تصویر Asset داخل APK
│   └── drwebgui_94186.png        # تصویر Asset داخل APK
├── output/
│   ├── outBd.db                  # دیتابیس SQLite بازسازی‌شده
│   ├── effective_key.bin         # کلید XOR مؤثر 64 بایتی
│   ├── solve.log                 # گزارش اجرای اسکریپت حل
│   └── flag.txt                  # فلگ نهایی
├── scripts/
│   ├── extract_winzip_aes.py     # رمزگشایی WinZip AES-256 و استخراج APK
│   ├── extract_hidden_hint.py    # استخراج راهنمای روسی از DEX
│   ├── rebuild_outbd.py          # بازسازی دیتابیس از wtf1.db
│   └── solve_flag.py             # اجرای زنجیره ردیف‌ها و ساخت فلگ
└── analysis/
    ├── hidden_hint_ru.txt        # متن روسی استخراج‌شده
    ├── hidden_hint_fa.md         # ترجمه و توضیح ابهام راهنما
    ├── receiver_chain.md         # زنجیره Receiverها و Broadcastها
    ├── liblastLib_arm64-v8a.so   # کتابخانه Native مورد تحلیل
    ├── liblastLib_StartKek.asm   # اسمبلی تابع JNI StartKek
    └── liblastLib_transform_helper.asm # اسمبلی تابع XOR و بازسازی داده
```

## 11. Hash فایل‌های کلیدی

| فایل | SHA-256 |
|---|---|
| `input/WeNeedYOU.zip` | `0d871bed9cb2b648c59f1a110e8af7d28a678eee1d82498c0e16b2842612a9cf` |
| `input/quiz.apk` | `003a8b0924bd5c5277588206d70d8e1e82329dabde14595b6d065af21e467032` |
| `input/wtf1.db` | `5e66468cc9c9022fd0408cd353e3027c0b656033f29b14cc24b91f7d91d865de` |
| `output/effective_key.bin` | `0695e52bf89994cff82d6f28f6498d711f96b0749792308130aaaca5a8323ade` |
| `output/outBd.db` | `4ce7421b3bc46185c4c643031c89b921d12483d883bbfae30dbd847ac12ab685` |

---

## 12. جمع‌بندی

مسیر حل به‌صورت خلاصه:

1. بازکردن آرشیو WinZip AES-256 با رمز `drweb`.
2. استخراج `quiz.apk` و بررسی DEXها و کتابخانه‌های Native.
3. استخراج راهنمای روسی از `UnusedActivity.setStringText()` در DEX.
4. پیدا کردن متد Native `MyReceiver3.StartKek` در `liblastLib.so`.
5. تشخیص XOR دوره‌ای 64 بایتی و دو ناحیه صفرشده از اسمبلی.
6. بازیابی کلید با Known-Plaintext از هدر استاندارد SQLite.
7. بازسازی `outBd.db` و تأیید آن با `PRAGMA integrity_check`.
8. دنبال‌کردن ردیف‌ها: `90 → 24 → 121 → 66`.
9. اتصال چهار مقدار و به دست آوردن فلگ.

**فلگ نهایی:**

```text
DrWeb2024{oJ8skYbyMfE7k8TpfTYg17BcfeBNdABViTeDPGDN2vs}
```
