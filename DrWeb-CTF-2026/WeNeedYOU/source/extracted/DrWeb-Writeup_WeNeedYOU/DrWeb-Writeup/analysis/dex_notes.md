# DEX نقاط کلیدی

## `MyReceiver3.onReceive`

کلاس: `Lcom/example/myapplication/MyReceiver3;`  
Code Item در نسخه فعلی DEX: `classes2.dex @ 0x187854`

ترتیب مهم دستورها (Offsetها بر حسب code unit):

```text
0000  Intent.getAction()
0019  مقایسه Action با "DialogiTarantino"
0021  نام Extra برابر "key_byte_array"
0023  Intent.getByteArrayExtra("key_byte_array")
002a  MyReceiver3.memovNet([B) -> نام کلاس
0032  MyReceiver3.poslednyiMem([B) -> نام متد
003e  Class.getDeclaredMethod(...)
0046  Method.invoke(...)
004a  new File(...)
004e  Context.getFilesDir()
0052  نام فایل "outBd.db"
0054  File(File, "outBd.db")
0066  new FileOutputStream(...)
006d  FileOutputStream.write(byte[])
0070  FileOutputStream.close()
```

این بخش نشان می‌دهد که داده خروجی متد Native به‌صورت مستقیم در `getFilesDir()/outBd.db` ذخیره می‌شود.

## `UnusedActivity.setStringText`

کلاس: `Lcom/example/myapplication/UnusedActivity;`  
متد: `setStringText()Ljava/lang/String;`  
Code Item در نسخه فعلی: `classes2.dex @ 0x187ebc`

متن راهنما در String Table عادی ذخیره نشده؛ متد یک `fill-array-data` دارد که Payload آن با `element_width = 1` و `element_count = 799` بایت، متن UTF-8 روسی را نگه می‌دارد. اسکریپت `scripts/extract_hidden_hint.py` این Payload را با پیدا کردن متد در DEX استخراج می‌کند.
