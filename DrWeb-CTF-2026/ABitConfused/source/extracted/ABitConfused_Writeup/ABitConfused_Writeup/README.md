# DrWeb CTF — ABitConfused

## Write-up کامل مهندسی معکوس `DearApplicants_10.exe`

> **نتیجه نهایی:** فلگ از ۶۹ جفت فراخوانی `Random.Next(min,max)` بازسازی می‌شود. تصادفی بودن مقادیر گمراه‌کننده است؛ هر بازه داخل یک بلوک ۱۶تایی قرار دارد و نیم‌بایت بالایی خروجی را ثابت نگه می‌دارد.

```text
DrWeb{1_h34Rd_y0u_kN0w_d07net_bUT_wH47_4b0u7_51735_1n_D07ru_s36mEn7?}
```

این بررسی به‌صورت **تحلیل ایستا (Static Analysis)** انجام شده است؛ فایل اجرایی challenge اجرا نشده است.

---

## ۱. فایل ورودی و شناسنامه باینری

آرشیو دریافت‌شده `ABitConfused.zip` شامل فایل زیر است:

```text
ABitConfused/DearApplicants_10.exe
```

مشخصات بررسی‌شده:

| ویژگی | مقدار |
|---|---|
| اندازه EXE | 2,047,488 bytes |
| SHA-256 | `ff595e370f44e5ec832a5e5348a37a6c7f60061b4a270c2c4199c9af213ad037` |
| معماری PE | PE32 / x86 (`0x14c`) |
| CLR metadata version | `v4.0.30319` |
| CLR header | 2.5 |
| Entry point token | `0x06000008` = MethodDef #8 |
| بخش اصلی کد | `.text` |

### استخراج و بررسی اولیه

در صورت نیاز به استخراج مجدد:

```bash
unzip -l ABitConfused.zip
unzip -o ABitConfused.zip -d extracted
file extracted/ABitConfused/DearApplicants_10.exe
sha256sum extracted/ABitConfused/DearApplicants_10.exe
objdump -x extracted/ABitConfused/DearApplicants_10.exe | less
```

PE دارای CLR header است؛ بنابراین با یک اسمبلی managed از خانواده .NET طرف هستیم، نه یک باینری native معمولی. در فایل‌های .NET، metadata و CIL در بخش‌های PE ذخیره می‌شوند و metadata اطلاعات typeها، fieldها، methodها و attributeها را نگه می‌دارد. برای پس‌زمینه به مستندات [Microsoft درباره Metadata و Self-Describing Components](https://learn.microsoft.com/en-us/dotnet/standard/metadata-and-self-describing-components) و استاندارد [ECMA-335](https://www.ecma-international.org/publications-and-standards/standards/ecma-335/) مراجعه کنید.

---

## ۲. شناسایی .NET و لایه مبهم‌سازی

در metadata تعداد زیادی identifier غیرعادی دیده می‌شود. تعداد tableهای مهم:

| Metadata table | تعداد row |
|---|---:|
| TypeDef (table 2) | 63 |
| Field (table 4) | 9,907 |
| MethodDef (table 6) | 1,254 |
| MemberRef (table 10) | 66 |
| StandAloneSig (table 17) | 24 |

بسیاری از نام‌های method و field به صورت Base64 ذخیره شده‌اند؛ در بعضی موارد چند قطعه Base64 به هم چسبانده شده‌اند. برای نمونه:

```text
c2V0X1N0ZWFtSURBZGRHcm91cExvYWQ=
    -> set_SteamIDAddGroupLoad

UmVsb2FkSW52b2tlSW5pdGlhbGl6ZQ==
    -> ReloadInvokeInitialize

QXdha2U=cmVtb3ZlX09uRXhlY3V0ZUNvbW1hbmQ=
    -> Awake + remove_OnExecuteCommand
```

همچنین TypeDefای با نام `AsStrongAsBebraAttribute` در metadata وجود دارد. این نام یک marker قابل مشاهده در همین نمونه است؛ اما صرف وجود آن برای نسبت‌دادن قطعی فایل به یک obfuscator عمومی خاص کافی نیست. در این write-up نام ابزار تولیدکننده را قطعی اعلام نمی‌کنیم.

### رشته‌های مستقیم در `#US`

Heap مربوط به User Strings فقط ۱۸۰ بایت است و رشته‌های قابل مشاهده‌اش عبارت‌اند از:

```text
DrWebCTF2024_challenge_we_wish_you_best_luck_challenger!!
dotpeak
dnspy
Decompile
ILspy
```

رشته اول شبیه flag است، اما **flag نهایی نیست**. این رشته‌ها سرنخ‌اند؛ مسیر اصلی flag در داده‌های تصادفی MethodDef #12 قرار دارد.

---

## ۳. بازسازی مقداردهی اولیه ماژول

در نوع `<Module>` تعداد ۹,۸۳۸ field وجود دارد. MethodDef #3 همان module initializer یعنی `.cctor` است.

در ابتدای آن یک delegate به یک تابع کمکی ساخته می‌شود. این تابع عملاً identity است و مقدار ورودی را بدون تغییر برمی‌گرداند. سپس `.cctor` تعداد زیادی field عددی را مقداردهی می‌کند. در انتهای IL این الگو دیده می‌شود:

```il
ldc.i4 1120
call MethodDef #2
ret
```

پس MethodDef #2 با آرگومان `1120` فراخوانی می‌شود. اسکریپت `solve.py` مقادیر static fieldها را با تفسیر ایستای دستورهای `ldc.i4` و `stsfld` بازسازی می‌کند؛ هیچ کدی از EXE اجرا نمی‌شود.

خروجی استخراج این مرحله در فایل زیر قرار دارد:

```text
evidence/module_static_fields.csv
```

این فایل مقادیر ۹,۸۳۷ field مقداردهی‌شده توسط `.cctor` را ثبت می‌کند. Field شماره ۱ بعداً توسط MethodDef #2 ساخته می‌شود.

---

## ۴. بازسازی آرایه فشرده‌شده ۱,۱۲۰ بایتی

MethodDef #2 بدنه‌ای بزرگ و مبهم‌شده دارد. در ابتدای آن تعداد زیادی local با ثابت‌های عددی مقداردهی می‌شوند. سپس:

1. یک `byte[1120]` ساخته می‌شود.
2. با ۱,۱۲۰ دستور `stelem.i1` مقدارهای آرایه نوشته می‌شوند.
3. بسیاری از مقدارها با عبارت‌های ریاضی ساده پنهان شده‌اند؛ نمونه‌هایی از عملیات: `add`، `sub`، `div` و `Math.Abs`.
4. چند call ظاهراً پیچیده فقط به helperهای identity ختم می‌شوند و مقدار را تغییر نمی‌دهند.
5. آرایه ۱,۱۲۰ بایتی به `MemoryStream` داده می‌شود.
6. `DeflateStream` در حالت Decompress داده را به قطعات ۲۵۶ بایتی می‌خواند.
7. قطعات با `Array.Copy` کنار هم قرار می‌گیرند و در Field شماره ۱ ذخیره می‌شوند.

اسکریپت همین بخش از IL را تا تکمیل ۱,۱۲۰ نوشتن آرایه تفسیر می‌کند و سپس از Deflate خام استفاده می‌کند:

```python
plain = zlib.decompress(compressed, -15)
```

`-15` مهم است؛ داده Deflate خام است و header معمول zlib ندارد.

نتیجه:

| مرحله | اندازه |
|---|---:|
| آرایه فشرده‌شده | 1,120 bytes |
| خروجی Deflate | 2,298 bytes |

فایل‌های استخراج‌شده:

```text
evidence/compressed_blob.bin
evidence/decompressed_blob.bin
evidence/decompressed_strings.txt
```

### محتوای داده بازشده

Blob شامل متن‌های مربوط به یک مصاحبه شغلی است؛ مثل پرسش‌های «Why should we hire you?» و «What are your greatest strengths?»، و همچنین متن‌های زیر:

```text
Awaiting answer:
Bad answer format
We will definetely call you back...
YOU ARE HIRED!!!
```

در انتهای blob رشته‌هایی برای تشخیص ابزار تحلیل و محیط مجازی نیز وجود دارد:

```text
Reflector
 dnspy
 dotpeak
 ILspy
 Decompile
Select * from Win32_ComputerSystem
Manufacturer
microsoft corporation
Model
VIRTUAL
vmware
Model
VirtualBox
nono
```

این موارد با وجود checkهای anti-analysis سازگارند. در MethodDef #20 از `ManagementObjectSearcher` و WMI استفاده شده؛ MethodDef #28 نام process و عنوان پنجره‌ها را بررسی می‌کند؛ MethodDef #29 به `Debugger.IsAttached` دسترسی دارد. این checkها برای تحلیل ایستا مانع نیستند.

---

## ۵. رمزگشایی رشته‌های زمان اجرا: MethodDef #1

MethodDef #1 نام ساده `unloadPlugins` دارد و امضای آن معادل زیر است:

```csharp
static string unloadPlugins(string unused, int offset, int length)
```

پارامتر اول در بدنه استفاده نمی‌شود. الگوریتم از نام method فراخواننده در StackTrace استفاده می‌کند:

1. `new StackTrace()` ساخته می‌شود.
2. `GetFrame(1).GetMethod().Name` نام method فراخواننده را برمی‌گرداند.
3. نام خام metadata (که ممکن است Base64 باشد) با `Encoding.Default` به byte تبدیل می‌شود.
4. روی byteها FNV-1a محاسبه می‌شود.
5. دو مرحله mixing روی hash اعمال می‌شود.
6. hash به offset ورودی اضافه می‌شود.
7. به اندازه `length` بایت از blob خوانده و با UTF-8 به string تبدیل می‌شود.

شبه‌کد بازسازی‌شده:

```csharp
int hash = unchecked((int)0x811C9DC5);
foreach (byte b in Encoding.Default.GetBytes(callerMethodName))
    hash = unchecked((hash ^ b) * 16777619);

hash = unchecked(hash + (hash << 13));
hash ^= hash >> 7; // arithmetic right shift, مطابق CIL 'shr'
int realOffset = unchecked(offset + hash);
return Encoding.UTF8.GetString(blob, realOffset, length);
```

ثابت‌های مهم:

| نام | مقدار |
|---|---:|
| FNV-1a offset basis | `0x811C9DC5` |
| FNV-1a prime | `16777619` / `0x01000193` |
| mixing اول | `hash += hash << 13` |
| mixing دوم | `hash ^= hash >> 7` |

نکته مهم: نام مورد استفاده hash، نام خام ذخیره‌شده در metadata است؛ نه نامی که با Base64 decode شده باشد. چون این نام‌ها ASCII هستند، برای byteهای ورودی این نمونه `ASCII` همان byteهای مورد انتظار را می‌دهد.

تابع `decrypt_blob_string()` با همین منطق در `solve.py` قرار دارد. رمزگشایی رشته‌ها برای فهم پیام‌های کنسول و promptها مفید است، اما برای استخراج flag نیازی به اجرای این تابع نیست.

---

## ۶. مسیر اصلی برنامه و آرایه `Bruh`

Entry point token برابر `0x06000008` است؛ یعنی MethodDef #8. امضای آن `void(string[] args)` است و نقش main را دارد.

در مسیر اصلی:

- یک نمونه از کلاس اصلی ساخته می‌شود.
- MethodDef #12 با `callvirt` فراخوانی می‌شود.
- MethodDef #12 فیلد instance با نام `Bruh` را مقداردهی می‌کند.
- فیلد `Bruh` از نوع jagged array معادل `int[][]` است و ۶۹ عنصر دارد.
- هر عنصر یک آرایه `int[2]` است.
- MethodDef #8 ورودی را به `char[]` تبدیل می‌کند و هر کاراکتر را با جفت عدد متناظر مقایسه می‌کند.

قسمت مهم منطق بررسی، پس از حذف state-machine obfuscation، به این شکل است:

```csharp
int actualHigh = (inputChar >> 4) & 0x0F;
int actualLow  = inputChar & 0x0F;

int expectedHigh = (pair[0] & 0xF0) >> 4;
int expectedLow  = (pair[1] >> 4) & 0x0F;

bool matches = actualHigh == expectedHigh && actualLow == expectedLow;
```

یعنی برنامه از نیم‌بایت بالایی هر یک از دو عدد استفاده می‌کند؛ چهار بیت پایین مقادیر تصادفی در مقایسه نقشی ندارند.

---

## ۷. کشف اصلی: ۱۳۸ فراخوانی `Random.Next` در MethodDef #12

MethodDef #12 (نام خام metadata: `UmVsb2FkSW52b2tlSW5pdGlhbGl6ZQ==`) یک `Random` می‌سازد و ۶۹ آرایه دوتایی تولید می‌کند. در مجموع ۱۳۸ فراخوانی به overload زیر وجود دارد:

```csharp
Random.Next(int minValue, int maxValue)
```

طبق مستندات Microsoft، `minValue` شامل بازه است ولی `maxValue` حد بالای **exclusive** است؛ بنابراین خروجی در بازه `[minValue, maxValue)` قرار می‌گیرد. [مستندات رسمی Random.Next](https://learn.microsoft.com/en-us/dotnet/api/system.random.next)

در این نمونه تمام بازه‌ها این ویژگی را دارند:

```text
min % 16 == 0
max - min == 15
```

مثلاً:

```csharp
int x = random.Next(64, 79); // 64 تا 78
```

هر مقدار ممکن در این بازه وقتی چهار بیت به راست شیفت داده شود، مقدار `4` می‌دهد:

```text
64 >> 4 = 4
65 >> 4 = 4
...
78 >> 4 = 4
```

بنابراین seed و خروجی دقیق Random اهمیتی ندارند. برای هر جفت، نیم‌بایت اول از high nibble بازه اول و نیم‌بایت دوم از high nibble بازه دوم مشخص است:

```python
character = ((min_1 >> 4) << 4) | (min_2 >> 4)
```

یا به شکل mask:

```python
character = (min_1 & 0xF0) | ((min_2 & 0xF0) >> 4)
```

### جدول کامل ۶۹ کاراکتر

در جدول زیر `max` به صورت exclusive نمایش داده شده است. ستون «نیم‌بایت‌ها» به ترتیب high nibble کاراکتر و low nibble کاراکتر است.

| ردیف | فراخوانی اول `Next(min,max)` | فراخوانی دوم `Next(min,max)` | نیم‌بایت‌ها | بایت | کاراکتر |
|---:|---:|---:|---:|---:|:---:|
| 1 | `[64,79)` | `[64,79)` | `4 / 4` | `0x44` | `D` |
| 2 | `[112,127)` | `[32,47)` | `7 / 2` | `0x72` | `r` |
| 3 | `[80,95)` | `[112,127)` | `5 / 7` | `0x57` | `W` |
| 4 | `[96,111)` | `[80,95)` | `6 / 5` | `0x65` | `e` |
| 5 | `[96,111)` | `[32,47)` | `6 / 2` | `0x62` | `b` |
| 6 | `[112,127)` | `[176,191)` | `7 / B` | `0x7b` | `{` |
| 7 | `[48,63)` | `[16,31)` | `3 / 1` | `0x31` | `1` |
| 8 | `[80,95)` | `[240,255)` | `5 / F` | `0x5f` | `_` |
| 9 | `[96,111)` | `[128,143)` | `6 / 8` | `0x68` | `h` |
| 10 | `[48,63)` | `[48,63)` | `3 / 3` | `0x33` | `3` |
| 11 | `[48,63)` | `[64,79)` | `3 / 4` | `0x34` | `4` |
| 12 | `[80,95)` | `[32,47)` | `5 / 2` | `0x52` | `R` |
| 13 | `[96,111)` | `[64,79)` | `6 / 4` | `0x64` | `d` |
| 14 | `[80,95)` | `[240,255)` | `5 / F` | `0x5f` | `_` |
| 15 | `[112,127)` | `[144,159)` | `7 / 9` | `0x79` | `y` |
| 16 | `[48,63)` | `[0,15)` | `3 / 0` | `0x30` | `0` |
| 17 | `[112,127)` | `[80,95)` | `7 / 5` | `0x75` | `u` |
| 18 | `[80,95)` | `[240,255)` | `5 / F` | `0x5f` | `_` |
| 19 | `[96,111)` | `[176,191)` | `6 / B` | `0x6b` | `k` |
| 20 | `[64,79)` | `[224,239)` | `4 / E` | `0x4e` | `N` |
| 21 | `[48,63)` | `[0,15)` | `3 / 0` | `0x30` | `0` |
| 22 | `[112,127)` | `[112,127)` | `7 / 7` | `0x77` | `w` |
| 23 | `[80,95)` | `[240,255)` | `5 / F` | `0x5f` | `_` |
| 24 | `[96,111)` | `[64,79)` | `6 / 4` | `0x64` | `d` |
| 25 | `[48,63)` | `[0,15)` | `3 / 0` | `0x30` | `0` |
| 26 | `[48,63)` | `[112,127)` | `3 / 7` | `0x37` | `7` |
| 27 | `[96,111)` | `[224,239)` | `6 / E` | `0x6e` | `n` |
| 28 | `[96,111)` | `[80,95)` | `6 / 5` | `0x65` | `e` |
| 29 | `[112,127)` | `[64,79)` | `7 / 4` | `0x74` | `t` |
| 30 | `[80,95)` | `[240,255)` | `5 / F` | `0x5f` | `_` |
| 31 | `[96,111)` | `[32,47)` | `6 / 2` | `0x62` | `b` |
| 32 | `[80,95)` | `[80,95)` | `5 / 5` | `0x55` | `U` |
| 33 | `[80,95)` | `[64,79)` | `5 / 4` | `0x54` | `T` |
| 34 | `[80,95)` | `[240,255)` | `5 / F` | `0x5f` | `_` |
| 35 | `[112,127)` | `[112,127)` | `7 / 7` | `0x77` | `w` |
| 36 | `[64,79)` | `[128,143)` | `4 / 8` | `0x48` | `H` |
| 37 | `[48,63)` | `[64,79)` | `3 / 4` | `0x34` | `4` |
| 38 | `[48,63)` | `[112,127)` | `3 / 7` | `0x37` | `7` |
| 39 | `[80,95)` | `[240,255)` | `5 / F` | `0x5f` | `_` |
| 40 | `[48,63)` | `[64,79)` | `3 / 4` | `0x34` | `4` |
| 41 | `[96,111)` | `[32,47)` | `6 / 2` | `0x62` | `b` |
| 42 | `[48,63)` | `[0,15)` | `3 / 0` | `0x30` | `0` |
| 43 | `[112,127)` | `[80,95)` | `7 / 5` | `0x75` | `u` |
| 44 | `[48,63)` | `[112,127)` | `3 / 7` | `0x37` | `7` |
| 45 | `[80,95)` | `[240,255)` | `5 / F` | `0x5f` | `_` |
| 46 | `[48,63)` | `[80,95)` | `3 / 5` | `0x35` | `5` |
| 47 | `[48,63)` | `[16,31)` | `3 / 1` | `0x31` | `1` |
| 48 | `[48,63)` | `[112,127)` | `3 / 7` | `0x37` | `7` |
| 49 | `[48,63)` | `[48,63)` | `3 / 3` | `0x33` | `3` |
| 50 | `[48,63)` | `[80,95)` | `3 / 5` | `0x35` | `5` |
| 51 | `[80,95)` | `[240,255)` | `5 / F` | `0x5f` | `_` |
| 52 | `[48,63)` | `[16,31)` | `3 / 1` | `0x31` | `1` |
| 53 | `[96,111)` | `[224,239)` | `6 / E` | `0x6e` | `n` |
| 54 | `[80,95)` | `[240,255)` | `5 / F` | `0x5f` | `_` |
| 55 | `[64,79)` | `[64,79)` | `4 / 4` | `0x44` | `D` |
| 56 | `[48,63)` | `[0,15)` | `3 / 0` | `0x30` | `0` |
| 57 | `[48,63)` | `[112,127)` | `3 / 7` | `0x37` | `7` |
| 58 | `[112,127)` | `[32,47)` | `7 / 2` | `0x72` | `r` |
| 59 | `[112,127)` | `[80,95)` | `7 / 5` | `0x75` | `u` |
| 60 | `[80,95)` | `[240,255)` | `5 / F` | `0x5f` | `_` |
| 61 | `[112,127)` | `[48,63)` | `7 / 3` | `0x73` | `s` |
| 62 | `[48,63)` | `[48,63)` | `3 / 3` | `0x33` | `3` |
| 63 | `[48,63)` | `[96,111)` | `3 / 6` | `0x36` | `6` |
| 64 | `[96,111)` | `[208,223)` | `6 / D` | `0x6d` | `m` |
| 65 | `[64,79)` | `[80,95)` | `4 / 5` | `0x45` | `E` |
| 66 | `[96,111)` | `[224,239)` | `6 / E` | `0x6e` | `n` |
| 67 | `[48,63)` | `[112,127)` | `3 / 7` | `0x37` | `7` |
| 68 | `[48,63)` | `[240,255)` | `3 / F` | `0x3f` | `?` |
| 69 | `[112,127)` | `[208,223)` | `7 / D` | `0x7d` | `}` |

تمام ۱۳۸ بازه از IL استخراج شده‌اند؛ جدول خام و offsetهای IL نیز در `evidence/random_ranges.csv` موجود است.

---

## ۸. بازسازی flag

با کنار هم گذاشتن ۶۹ کاراکتر، خروجی به دست می‌آید:

```text
DrWeb{1_h34Rd_y0u_kN0w_d07net_bUT_wH47_4b0u7_51735_1n_D07ru_s36mEn7?}
```

تطبیق مستقل:

- طول flag برابر ۶۹ کاراکتر است.
- آرایه `Bruh` نیز دقیقاً ۶۹ جفت دارد.
- اولین شش کاراکتر از جفت‌ها `DrWeb{` می‌شود.
- آخرین جفت `0x7d` یعنی `}` را می‌سازد.
- هر ۱۳۸ بازه در یک bucket شانزده‌تایی قرار دارند؛ بنابراین نتیجه به seed یا زمان اجرای `Random` وابسته نیست.

---

## ۹. اجرای solver

نیازمندی: Python 3.10 یا جدیدتر. هیچ package خارجی لازم نیست؛ اسکریپت فقط از standard library استفاده می‌کند.

از ریشه پوشه بسته:

```bash
python3 solve.py input/DearApplicants_10.exe -o evidence/reproduced
```

خروجی مورد انتظار:

```text
[+] PE32/.NET metadata version: v4.0.30319
[+] SHA-256: ff595e370f44e5ec832a5e5348a37a6c7f60061b4a270c2c4199c9af213ad037
[+] module static field values recovered: 9837
[+] compressed bytes: 1120 -> Deflate raw bytes: 2298
[+] Random.Next calls: 138 -> pairs: 69
[+] FLAG: DrWeb{1_h34Rd_y0u_kN0w_d07net_bUT_wH47_4b0u7_51735_1n_D07ru_s36mEn7?}
```

Solver این مراحل را انجام می‌دهد:

1. PE و CLR metadata را parse می‌کند.
2. tableهای لازم را از `#~` و heapهای `#Strings`, `#US`, `#Blob` می‌خواند.
3. مقدارهای ثابت `.cctor` را از IL بازیابی می‌کند.
4. MethodDef #2 را تا ۱,۱۲۰ دستور `stelem.i1` تفسیر می‌کند.
5. buffer را با Deflate خام باز می‌کند.
6. MethodDef #12 را decode می‌کند و ۱۳۸ فراخوانی `Random.Next` را پیدا می‌کند.
7. بازه‌ها را جفت می‌کند، ثابت بودن high nibble را assert می‌کند و ۶۹ بایت را می‌سازد.
8. فایل‌های evidence را در output directory می‌نویسد.

---

## ۱۰. محتویات این بسته

```text
ABitConfused_Writeup/
├── README.md
├── solve.py
├── requirements.txt
├── reconstructed_logic.cs
├── references.md
├── SAMPLE_OUTPUT.txt
├── SHA256SUMS.txt
├── input/
│   ├── ABitConfused.zip
│   └── DearApplicants_10.exe
└── evidence/
    ├── compressed_blob.bin
    ├── decompressed_blob.bin
    ├── decompressed_strings.txt
    ├── flag.txt
    ├── method_map.md
    ├── module_static_fields.csv
    ├── random_ranges.csv
    ├── summary.json
    └── user_strings.txt
```

| فایل | توضیح |
|---|---|
| `solve.py` | solver کامل و مستقل، بدون نیاز به اجرای EXE |
| `reconstructed_logic.cs` | بازسازی خوانای منطق decrypt، تولید جفت‌ها و بررسی nibbleها |
| `compressed_blob.bin` | آرایه فشرده‌شده ۱,۱۲۰ بایتی که از IL ساخته شده |
| `decompressed_blob.bin` | داده ۲,۲۹۸ بایتی پس از Deflate |
| `decompressed_strings.txt` | نمایش UTF-8 داده بازشده |
| `user_strings.txt` | رشته‌های heap مستقیم `#US` |
| `module_static_fields.csv` | مقادیر static fieldهای بازیابی‌شده از `.cctor` |
| `random_ranges.csv` | تمام ۶۹ جفت بازه، nibbleها، کاراکتر و offsetهای IL |
| `summary.json` | خلاصه metadata، hash و نتیجه اجرای solver |
| `method_map.md` | نقشه متدهای مهم و نقششان |
| `flag.txt` | flag نهایی |

---

## ۱۱. نکات و محدودیت‌های تحلیل

- EXE برای رسیدن به flag اجرا نشده است؛ نتیجه از PE metadata و CIL استخراج شده است.
- تابع `decrypt_blob_string()` در solver پیاده‌سازی شده، اما بازیابی flag به آن وابسته نیست؛ مسیر مستقیم‌تر از بازه‌های `Random.Next` به دست می‌آید.
- جدول `random_ranges.csv` منبع دقیق اعداد جدول flag است؛ اگر خواستید هر سطر را دستی بازبینی کنید، offsetهای IL نیز ثبت شده‌اند.
- نام `AsStrongAsBebraAttribute` در فایل مشاهده شده است. نسبت‌دادن قطعی این marker به یک محصول عمومی خاص، بدون تطبیق منبع یا fingerprint مستقل، قابل دفاع نیست.
- `reconstructed_logic.cs` بازسازی خوانای منطق مهم است، نه decompilation یک‌به‌یک کل برنامه اصلی.

**خلاصه ایده حل:** برنامه ۶۹ جفت عدد تصادفی تولید می‌کند، اما هر عدد فقط در بازه‌ای ۱۵تایی با مرزهای هم‌تراز ۱۶ قرار می‌گیرد. checker تنها high nibble هر عدد را مصرف می‌کند؛ پس چهار بیت مؤثر هر عدد از خود بازه مشخص‌اند و با کنار هم گذاشتن دو nibble در هر جفت، flag کامل به دست می‌آید.
