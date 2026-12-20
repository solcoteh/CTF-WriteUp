# منابع و مطالعه تکمیلی

این منابع برای فهم فرمت و ابزارهای مورد استفاده‌اند؛ نتیجه مخصوص challenge از خود فایل `DearApplicants_10.exe` استخراج شده است.

1. **Microsoft Learn — Metadata and Self-Describing Components**  
   توضیح می‌دهد metadata و CIL در PEهای .NET قرار می‌گیرند و metadata اطلاعات typeها، memberها و attributeها را توصیف می‌کند.  
   https://learn.microsoft.com/en-us/dotnet/standard/metadata-and-self-describing-components

2. **ECMA-335 — Common Language Infrastructure (CLI)**  
   استاندارد اصلی CLI؛ شامل metadata، CIL instruction set و binary formats. برای tableها، tokenها و IL مرجع پایه است.  
   https://www.ecma-international.org/publications-and-standards/standards/ecma-335/

3. **ILSpy**  
   دیکامپایلر متن‌باز و cross-platform برای .NET؛ برای مشاهده C# بازسازی‌شده و IL مناسب است.  
   https://github.com/icsharpcode/ILSpy

4. **dnSpyEx**  
   نسخه غیررسمی/ادامه‌یافته dnSpy؛ debugger و assembly editor برای .NET.  
   https://github.com/Heyter/dnSpyEx

5. **Microsoft Learn — Random.Next**  
   مستندات overload `Next(minValue, maxValue)` مشخص می‌کند حد پایین inclusive و حد بالا exclusive است. همین نکته برای اثبات ثابت بودن nibbleها ضروری است.  
   https://learn.microsoft.com/en-us/dotnet/api/system.random.next

6. **AsStrongAsFuck — GitHub repository**  
   نمونه‌ای از obfuscator کنسولی برای اسمبلی‌های .NET. در فایل حاضر marker قابل مشاهده `AsStrongAsBebraAttribute` است؛ این write-up ادعا نمی‌کند که این فایل قطعاً با همان پروژه تولید شده است.  
   https://github.com/decay88/AsStrongAsFuck

## یادداشت درباره ادعای obfuscator

وجود نام `AsStrongAsBebraAttribute` در TypeDefهای فایل یک مشاهده مستقیم از metadata است. جست‌وجوی وب برای همین نام، منبع عمومی قابل اتکایی که آن را به یک نسخه/پروژه مشخص متصل کند پیدا نکرد. بنابراین از نسبت‌دادن قطعی به `AsStrongAsFuck` یا نویسنده مشخص خودداری شده است.
