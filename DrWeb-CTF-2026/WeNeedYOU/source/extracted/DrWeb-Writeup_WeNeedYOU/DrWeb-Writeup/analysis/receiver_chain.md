# خلاصه زنجیره Receiverها و Nativeها

تحلیل روی نسخه `arm64-v8a` انجام شده است. نام‌ها و Actionها از DEX و رشته‌های `.rodata` کتابخانه‌های Native استخراج شده‌اند.

```text
PrybilGodzhiSatoru
    |
    v
MyReceiver.onReceive()
    |
    | native: vseyKuchke([B)
    | lib: libsandwitchLib.so
    | Intent action: AltushkiSgosUslug
    | extra: key_byte_array
    v
MyReceiver2.onReceive()
    |
    | native: smackThat_aLoliMou([B)
    | lib: libTobi_King_tsigan.so
    | Intent action: DialogiTarantino
    | extra: key_byte_array
    v
MyReceiver3.onReceive()
    |
    | resolves StartKek([B) reflectively
    | lib: liblastLib.so
    | opens assets/wtf1.db
    v
getFilesDir()/outBd.db
```

## شواهد استاتیک

- `MyReceiver.onReceive()` در DEX اکشن `PrybilGodzhiSatoru` را بررسی می‌کند و Extra با نام `key_byte_array` را می‌خواند.
- `libsandwitchLib.so` متد JNI با نام `Java_com_example_myapplication_MyReceiver_vseyKuchke` را صادر می‌کند. رشته‌های Native آن شامل `AltushkiSgosUslug`، `key_byte_array` و `sendBroadcast` هستند.
- `MyReceiver2.onReceive()` اکشن `AltushkiSgosUslug` را بررسی می‌کند.
- `libTobi_King_tsigan.so` متد JNI با نام `Java_com_example_myapplication_MyReceiver2_smackThat_1aLoliMou` را صادر می‌کند. رشته‌های آن شامل `DialogiTarantino`، `key_byte_array` و `sendBroadcast` هستند.
- `MyReceiver3.onReceive()` اکشن `DialogiTarantino` را بررسی می‌کند، با دو متد Native نام کلاس و نام متد را به‌صورت پویا به دست می‌آورد، سپس متد `StartKek([B)[B` را اجرا می‌کند.
- پس از بازگشت آرایه بایت، کد Java آن را در فایلی با نام `outBd.db` زیر `getFilesDir()` می‌نویسد.
- `liblastLib.so` متد `Java_com_example_myapplication_MyReceiver3_StartKek` را صادر می‌کند و در آن `AAssetManager_open` با نام Asset برابر `wtf1.db` دیده می‌شود.

## نکته درباره روش حل این Writeup

برای حل لازم نیست تمام داده‌های میانی Broadcastها را بازسازی کنیم. تابع `StartKek` از یک کلید ۶۴ بایتی با XOR دوره‌ای استفاده می‌کند. چون خروجی یک SQLite معتبر است، ۶۴ بایت اول هدر SQLite معلوم است و می‌توان کلید مؤثر را با Known-Plaintext Recovery به دست آورد. سپس الگوریتم Native را مستقیماً روی `wtf1.db` اجرا می‌کنیم.
