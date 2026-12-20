# نقشه متدهای مهم

نام‌های `raw` همان نام‌هایی هستند که در metadata ذخیره شده‌اند. هرجا نوشته شده Base64، مقدار decode شده صرفاً برای خوانایی است؛ runtime/StackTrace نام خام metadata را می‌بیند.

| MethodDef | نام خام / نام قابل خواندن | نقش مشاهده‌شده |
|---:|---|---|
| #1 | `unloadPlugins` | رمزگشایی string بر اساس نام method فراخواننده؛ FNV-1a + mixing + slice از blob |
| #2 | `QXdha2U=cmVtb3ZlX09uRXhlY3V0ZUNvbW1hbmQ=` → `Awake` + `remove_OnExecuteCommand` | ساخت buffer فشرده ۱۱۲۰ بایتی و بازکردن آن با Deflate؛ خروجی در Module Field #1 |
| #3 | `.cctor` | مقداردهی ۹,۸۳۷ field ثابت و فراخوانی MethodDef #2 با طول ۱۱۲۰ |
| #4 | `checkTimerRestart|HasPermission|DeleteGroup` | helper identity که delegate ساخته‌شده در `.cctor` به آن اشاره می‌کند |
| #5 | `GetTypesFromInterface` | helper identity یک‌پارامتری که در ساخت buffer استفاده می‌شود |
| #8 | `c2V0X1N0ZWFtSURBZGRHcm91cExvYWQ=` → `set_SteamIDAddGroupLoad` | Entry point؛ خواندن ورودی، فراخوانی generator و بررسی کاراکترها |
| #12 | `UmVsb2FkSW52b2tlSW5pdGlhbGl6ZQ==` → `ReloadInvokeInitialize` | ساخت آرایه `int[69][]` در فیلد `Bruh` با ۱۳۸ فراخوانی `Random.Next` |
| #20 | `get_Permissionsget_Help<Initialize>b__13_0` | WMI `Win32_ComputerSystem`؛ anti-VM check |
| #28 | `Awakeremove_OnPluginUnloadingLoad` | بررسی نام process و عنوان پنجره‌ها؛ anti-analysis check |
| #29 | `set_HoursPlayedLastTwoWeeksIsDependencyLoadedGetOpenWindows` | دسترسی به `Debugger.IsAttached` |
| #31 | `ParseBoolget_TranslationsParseUInt16` | بررسی process جاری / handle |
| #32 | `.ctor` | سازنده کلاس اصلی؛ در metadata به `Process.GetProcesses` نیز ارجاع دارد |

## ارتباط مسیر flag

```text
Module .cctor (#3)
   ├── static field constants
   └── Method #2 (1120)
         └── compressed byte[] -> Deflate -> 2298-byte blob
               └── Method #1 decrypts runtime strings using caller-name hash

Entry point (#8)
   └── Method #12
         └── Bruh: int[69][]
               ├── 138 × Random.Next(min,max)
               └── two high nibbles per character

Entry point checker (#8)
   └── compares (char >> 4) & 0xF and char & 0xF
       with the high nibbles of Bruh[i][0] and Bruh[i][1]
```
