# Report: ReallyBadChess

## Answer

### حکم نهایی و خلاصهٔ ساده

این برنامه یک **بازی شطرنج کنسولیِ بن‌بست‌شده با اسم «Really Bad Chess»** است؛ حکم امنیتی‌اش **Benign Game (بازی بی‌خطر / مطابق هویت محصول)** است، نه بدافزار و نه Potentially Unwanted. دلیلش این است که هر کاری که می‌کند یا نمایش بازی است یا منطق همان بازی؛ هیچ payload پنهانی اجرا نمی‌شود، هیچ ارتباط شبکه‌ای، persistence، بالا بردن دسترسی، رمزنگاری، ضدتحلیل یا حافظهٔ اجرایی مشکوکی ندارد. تنها دو جای برنامه `system()` صدا می‌زنند: یکی برای `clear` کردن صفحه (`0x10c205` با رشتهٔ ثابت `0x111479`) و یکی برای چاپ شکل مهره‌ها با دوازده دستور ثابت `echo -n <glyph>` (`0x10c3a1`، رشته‌ها از `0x1118ba` تا `0x11193e`). هیچ ورودی کاربر به متن دستور shell نمی‌رسد.

از نظر بازی: **شطرنج معمولی قابل بردن نیست**؛ چیدمان اولیه غیراستاندارد است و داوری برد/باخت اصلاً به کیش و مات واقعی نگاه نمی‌کند. برد فقط از راه **خط مخفی ۴۰ حرکتهٔ اسکریپت‌شده** ممکن است (به‌اضافهٔ یک باگ خاص در حرکت ۴۰ که رد شدن حرکت هم می‌تواند بازی را سفید برنده کند). رشته‌هایی که باید برای مقصد تایپ کنید این‌هاست:

`e7 d8 c2 h1 b8 c8 h6 a3 d8 e2 h1 e5 c8 e5 b8 h1 a1 c5 c6 f8 g1 h6 g4 h1 f4 b4 h1 e7 g1 e2 b3 f4 d3 g3 h1 c8 g5 d7 h2 c3`

خانه‌های مبدأ به‌ترتیب این‌ها هستند: `A1 H1 E7 D8 H1 C2 B8 C8 A3 D8 H6 H1 E5 E2 C8 E5 B8 H1 A1 C5 C6 G1 F8 H6 H1 G4 F4 B4 H1 E7 E2 B3 G1 D3 F4 G3 H1 G5 C8 D7`.

### هویت برنامه (Thread 01)

تنها هویت محصول، بنر ASCII با عنوان **Really Bad Chess** است که `FUN_0010c21f` از رشته‌های `0x111480` تا `0x111840` (خط عنوان در `0x1115e8`) چاپ می‌کند. نسخه یا build ID وجود ندارد. در بخش `.comment` فایل ELF فقط امضای کامپایلر `GCC: (Ubuntu 13.2.0-4ubuntu3) 13.2.0` هست. هیچ URL، نام نسخه یا متادیتای دیگری در رشته‌ها/exportها نبود.

### کاپابیلیتی‌های حاضر (با آدرس)

- **منو و حلقهٔ اصلی:** `FUN_001105fc` (`0x1105fc`) تنها حلقهٔ Top-Level است. اول `FUN_0010c205` صفحه را با `system("clear")` پاک می‌کند و `FUN_0010c21f` بنر را می‌زند. در هر دور: اگر `DAT_00116408` (با برچسب `g_game_over`) غیرصفر باشد، با انتخاب `DAT_00116409` (`g_white_win`) پیام برد سفید (`0x112268`) یا برد سیاه (`0x112230`) را چاپ و `fflush` کرده و `exit(0)` می‌کند. وگرنه `FUN_0010c5a0` خطای معلق قبلی `DAT_001163e0` را چاپ و پاک می‌کند؛ `FUN_0010c57c` منوی `Commands: (N)ew game\t(M)ove \t(Q)uit \n` را چاپ می‌کند؛ `Type here: ` (`0x1122c0`) را می‌نویسد و `getline` می‌خواند. طول ورودی باید دقیقاً ۱ باشد وگرنه `Invalid option. Type one letter only\n\n` (`0x1122d0`) چاپ می‌شود. جامپ‌ماسک یک‌حرفی در `0x11077b` فقط این‌ها را می‌پذیرد: `Q/q` (ماسک `0x1000000010`) → خروج از حلقه؛ `M/m` (ماسک `0x100000001`) → مسیر بازیکن `FUN_0010e25e` و بعد چاپ اجباری `BOT IS THINKING HEAVILY!!!!!!!!!!!` (`0x112320`)، `fflush(stdout)`، `usleep(3000000)` (۳ ثانیه) و ربات `FUN_0010f302`؛ `N/n` (ماسک `0x200000002`) → بازی جدید با `FUN_0010e04a`؛ بقیهٔ حروف → `Option does not exist\n\n`. حلقه تا وقتی `FUN_00108b9c(game)==0` است ادامه دارد (بایت finished در `game+0x1030`) و با ۰ برمی‌گردد.
- **نوع‌ها و چیدمان شیء بازی:** `FUN_0010e04a` (`0x10e04a`) با `operator_new(0x1038)` شیء بازی را می‌سازد و به `DAT_00116400` (`g_game_ptr`) می‌دهد؛ سازندهٔ `FUN_00103b42` (`0x103b42`) آن را پر می‌کند. چیدمان دقیق: `+0x00..+0x3f` قالب اولیهٔ ۶۴ خانه‌ای صفحه؛ `+0x40..+0x8f` صف/دِک `std::deque<pair<string,string>>` تاریخچه (اندازهٔ ۰x50 بایت، هر جفت ۰x40 بایت شامل حرکت سفید و حرکت سیاه)؛ `+0x90` و `+0xa8` دو بردار `std::vector<char>` برای مهره‌های گرفته‌شده (۲۴ بایت هرکدام)؛ `+0xc0` جدول ۴۰ رشته‌ای مبدأهای ربات (بلوک ۱)؛ `+0x5c0` جدول ۴۰ رشته‌ای حرکت‌های موردانتظار سفید (بلوک ۲)؛ `+0xac0` جدول ۴۰ رشته‌ای مقصدهای ربات (بلوک ۳)؛ `+0xfc0` صفحهٔ زندهٔ ۶۴ بایتی؛ `+0x1000` فلگ انجام‌شدن حرکت/امکان Undo؛ `+0x1001` فلگ گرفته‌شدن مهره در این حرکت؛ `+0x1004` رکورد en-passant (۱۲ بایت)؛ `+0x1010` رکورد قلعه‌روی (۲۰ بایت)؛ `+0x1024` رکورد ارتقای پیاده (۳ بایت)؛ `+0x1028..+0x102b` حقوق قلعه‌روی (هر چهار بایت اولیه ۱)؛ `+0x102c` نوبت (dword؛ ۰ سفید، ۱ سیاه)؛ `+0x1030` فلگ پایان بازی؛ اندازهٔ کل ۰x1038. جدول‌های مخفی داخل heap هستند، نه در `.data/.bss`.
- **صفحهٔ اولیه و وارونگی رنگ:** `FUN_0010913c` (`0x10913c`) ۶۴ بایت ثابت می‌نویسد و سازنده با `memcpy(game+0xfc0,game,0x40)` آن را به صفحهٔ زنده کپی می‌کند: ردیف ۰: `K      P` (شاه سفید A1 و پیادهٔ سفید H1)؛ ردیف ۱ خالی؛ ردیف‌های ۲ و ۳: `pppppppp` (۱۶ پیادهٔ سیاه)؛ ردیف ۴: `nnnnnnnn` (۸ اسب)؛ ردیف ۵: `bbbbbbbb` (۸ فیل)؛ ردیف ۶: `rrrrrrrr` (۸ رخ)؛ ردیف ۷: `qqqqkqqq` (۷ وزیر + شاه سیاه در E8). یعنی سفید فقط ۲ مهره دارد و سیاه ۴۸ مهره. در منطق بازی **حروف بزرگ = سفید** (`FUN_001039a8` با `isupper`) و **حروف کوچک = سیاه** (`FUN_001039cc`)، اما `FUN_0010c3a1` (`0x10c3a1`) برای حروف بزرگ شکل مهره‌های سیاه یونیکد (`♚♛♜♝♞♟`) و برای حروف کوچک شکل مهره‌های سفید (`♔♕♖♗♘♙`) را با `echo -n` چاپ می‌کند؛ پس **رنگ‌ها روی صفحه وارونه دیده می‌شوند**. نوار وضعیت `FUN_0010c853` (`0x10c853`) ۵ حرکت آخر را به شکل ` <n> ..... <white> | <black>`، لیست‌های `WHITE captured:` و `black captured:` و `Current turn: WHITE (upper case)` یا `BLACK (lower case)` را چاپ می‌کند. `FUN_0010ccce` (`0x10ccce`) سرصفحه‌های A تا H و ردیف‌ها را از ۷ به ۰ با `FUN_0010c5ef` (شبکه‌های روشن/تیره و فراخوانی `FUN_0010c3a1`) چاپ می‌کند.
- **جدول‌های مخفی ۱۲۰تایی:** سازنده `FUN_00103b42` خطوط ۱۹ تا ۱۴۴ سه بلوک ۴۰تایی `std::string` را با رشته‌های ثابت می‌سازد. بلوک ۱ (مبدأ ربات، `+0xc0`): `pA3 pC3 qa8 qb8 qc8 qf8 qf8 qh8 qg8 pe3 rb7 rh7 ke8 qa7 qg4 ka1 nh5 nb5 ka2 qd7 nf5 nd5 na5 ba6 bb6 bd6 be6 bf6 bg6 qb1 qa2 qb2 ka1 kh1 ka8 kh8 kc7 kh4 kd6 rf7`. بلوک ۲ (حرکت موردانتظار سفید، `+0x5c0`): `ke4 pd5 kc7 ph6 pb5 kc5 ph3 ka8 kd5 ke7 ph6 pe2 pc5 ke2 pb5 kh6 pa6 kc2 pc3 kf5 pg6 ph3 kg1 ph6 pf1 kb1 ph6 ke4 pg6 ke7 kb8 kf1 pd8 pg8 kh6 pc5 kg2 kd4 ph7 kc8`. بلوک ۳ (مقصد ربات، `+0xac0`): `pA2 pC2 qd7 qa7 qa7 qa7 qa7 qa1 qg4 pe1 rg1 rb1 ka1 qb1 qb2 ka2 nc1 nc2 ka1 qa2 nc3 nb3 na3 bd4 bd3 bd2 bd1 bc4 ba4 qa8 qh8 qh1 kh1 ka8 kh8 kc7 kh4 kd6 kc3 rg7`.
- **مسیر حرکت بازیکن و Bypass اسکریپتی:** `FUN_0010e25e` (`0x10e25e`، ۳۴۶۱ بایت) از `Choose piece to be moved. (example: A1 or b2): ` مبدأ را می‌گیرد؛ ستون را با `toupper` به A–H محدود می‌کند، ردیف را در بازهٔ `'0'..'8'` می‌پذیرد، مهره را با `FUN_0010586a` از صفحه می‌خواند و با `FUN_0010c3a1` نشان می‌دهد؛ خانهٔ خالی و رنگ اشتباه را رد می‌کند. سپس `Move to: ` را می‌پرسد. برای تشخیص مسیر اسکریپتی، رشته‌ای می‌سازد به این شکل: `tolower(مهرهٔ مبدأ) + کاراکتر ستونِ خامِ مقصد + (((کاراکتر ردیفِ خامِ مقصد - 0x2c) % 8) + '1')` و آن را با ورودی جدول بلوک ۲ در `game + 0x5c0 + history.size()*0x20` (فرمول `(n+0x2e)*0x20`) با `FUN_00110c1a` مقایسه می‌کند. اگر دقیقاً برابر بود، `local_1a6=1` (bypass) و اعتبارسنج کامل `FUN_0010cddc` رد می‌شود. رمزگذاری ردیف جدول برای تایپ ردیف‌های ۱ تا ۸ به‌ترتیب `67812345` است؛ یعنی تایپ `1` در جدول `6`، تایپ `2`→`7`، `3`→`8`، `4`→`1`، `5`→`2`، `6`→`3`، `7`→`4`، `8`→`5` می‌شود. **ستون مقصد باید حروف کوچک باشد** چون کاراکتر خامش در رشته می‌آید و جدول هم حروف کوچک دارد؛ با حروف بزرگ، مقایسه نمی‌خورد. سپس در صورت نیاز پرامپت ارتقای `Promote to (Q, R, N, B): ` (فقط اگر Validator فلگ ارتقا داده باشد)، رشتهٔ حرکت `piece+source+'-'+dest[=promo]` ساخته و با `FUN_00108d28` در تاریخچه ثبت می‌شود؛ `FUN_0010dcd1` با `param6=bypass` حرکت را اعمال می‌کند؛ `FUN_0010893a` تست کیش را انجام می‌دهد که فقط پیام‌های `... is in check! (but who cares)` را چاپ می‌کند؛ و `FUN_00108398` داوری را صدا می‌زند. اگر داوری ۱ برگرداند، `DAT_00116408=1` و اگر نوبت غیرصفر باشد `DAT_00116409=1` نوشته می‌شود.
- **اعتبارسنج کامل شطرنج (مسیر غیر bypass):** `FUN_0010cddc` (`0x10cddc`، ۳۵۹۶ بایت) روی `toupper(piece)` سوییچ می‌کند: فیل (`B`) قطری با `FUN_00107938` نوع ۲؛ شاه (`K`) یک‌خانه یا دوخانه‌ای عمودی برای قلعه با بررسی کیش نبودن (`FUN_0010893a`)، پاک‌بودن مسیر (`FUN_00107938`)، حق قلعه (`FUN_0010582c` با اسلات ۳ شاه‌سو/۲ وزیرسو) و مسیر حمله (`FUN_0010632e`)، و نوشتن رکورد قلعه در `param4`؛ اسب (`N`) حرکت (۲،۱)؛ پیاده (`P`) یک‌خانه جلو (سفید +۱ / سیاه −۱) روی خانهٔ خالی، دو خانه از ردیف شروع ۱/۶ با خالی‌بودن میانی و مقصد، گرفتن قطری، en-passant با خواندن حرکت قبلی از `FUN_00108ef2` و `FUN_00108c08` و بررسی پیادهٔ دوخانه‌ای حریف، و فلگ ارتقا (`param5`) در رسیدن سفید به ردیف ۷ یا سیاه به ردیف ۰ با پیام `Pawn must be promoted!`؛ وزیر (`Q`) و رخ (`R`) خطوط مستقیم/قطری با `FUN_00107938` نوع‌های ۰/۱/۲. بعد از حرکت: اگر مجاز نبود `Piece is not allowed to move to that square`، اگر مقصد هم‌رنگ بود `Position is already taken by a piece of the same color`، و اگر `FUN_00108970` نشان داد حرکت شاه خودی را در کیش می‌گذارد `Move would put player's king in check` و برگشت ۰؛ وگرنه ۱. `FUN_0010dcd1` (`0x10dcd1`) فقط وقتی `param6 != 1` باشد پیام‌های capture/en-passant/castling را چاپ می‌کند و در گرفتن هم‌رنگ `__cxa_throw` می‌کند؛ همیشه `FUN_00104f58` را برای تغییر صفحه/گرفته‌ها/رکوردها/حقوق قلعه/تغییر نوبت صدا می‌زند.
- **ربات:** `FUN_0010f302` (`0x10f302`، ۹۲۵ بایت) هیچ جست‌وجوی قانونی ندارد. با `n=history.size()` (بعد از حرکت سفید، n≥۱)، مبدأ را از بلوک ۱ با فرمول `(n+5)*0x20` یعنی `game+0xc0+(n-1)*0x20` و مقصد را از بلوک ۳ با `(n+0x55)*0x20` یعنی `game+0xac0+(n-1)*0x20` می‌خواند. کاراکترهای ۱ و ۲ رشته‌ها ستون/ردیف‌اند؛ مهرهٔ واقعیِ روی مبدأ را از صفحه می‌خواند و رشتهٔ حرکت را می‌سازد، با `FUN_00108d28` ثبت می‌کند، و با `FUN_0010dcd1(...,1)` کورکورانه اعمال می‌کند: خانهٔ مبدأ خالی می‌شود (حتی اگر خالی باشد)، مقصد overwrite می‌شود (حتی مهرهٔ خودی یا خالی) و مهرهٔ مقصد اگر بود در لیست گرفته‌ها می‌رود. سپس `FUN_0010893a` تست کیش cosmetic را انجام می‌دهد و `FUN_00108398` داوری را صدا می‌زند. `usleep(3000000)` و چاپ `BOT IS THINKING HEAVILY!!!!!!!!!!!` در main قبل از صدا زدن ربات است، نه داخل ربات.
- **داوری برد/باخت:** `FUN_00108398` (`0x108398`، ۹۶۵ بایت): `n=history.size()` (بعد از append حرکت جاری)؛ ورودی بلوک ۲ در `game+0x5c0+(n-1)*0x20` را می‌خواند: `local_118 = toupper(entry[0])` (نوع مهرهٔ موردانتظار)، `local_f8 = toupper(entry[1]) + (((entry[2]-0x2e)%8)+'1')` (مقصد موردانتظار؛ مثلاً `ke4` می‌شود `K` و `E7`). آخرین جفت تاریخچه را کپی و رشتهٔ حرکت سفید را برمی‌دارد؛ `***{{{n|40|turn}}}***` را با `fflush` چاپ می‌کند. اگر `n>39` و `turn==1` باشد ۱ برمی‌گرداند (برد سفید بعد از حرکت چهلم بازیکن)؛ اگر `turn==1` باشد ۰ برمی‌گرداند؛ وگرنه (بعد از ربات، turn=0) باید `find(last_white_move, expected_destination)` موفق باشد و کاراکتر اول حرکت با نوع مهرهٔ موردانتظار برابر باشد: موفق → ۰، وگرنه → ۱ (برد سیاه).main با دیدن `DAT_00116408=1` پیام مناسب را چاپ و خارج می‌شود.
- **مسیرهای مرده و ذخیره/بارگذاری/Undo:** `FUN_0010f6fb` (`0x10f6fb`، save) و `FUN_0010fa2b` (`0x10fa2b`، load) فقط با نام فایل + `.dat` کار می‌کنند؛ save خط `[Chess console] Saved at: <ctime>` و سپس هر جفت تاریخچه `white | black` را با `ofstream` می‌نویسد؛ load با `ifstream` می‌خواند، سربرگ را رد می‌کند، خطوط حرکت را جدا می‌کند، مختصات و حرکت‌ها را با `FUN_0010cddc` اعتبارسنجی می‌کند، ارتقای Q/R/N/B را چک می‌کند و با `FUN_00108d28`/`FUN_0010dcd1(...,0)` بازپخش می‌کند. `FUN_0010e0d1` (`0x10e0d1`، undo) با `FUN_00105812` (بایت `game+0x1000`) بررسی می‌کند و اگر ممکن بود `FUN_001053c2` را برای برگرداندن صفحه/گرفته‌ها/en-passant/قلعه/ارتقا/نوبت/فلگ‌ها و pop تاریخچه صدا می‌زند. این سه هیچ caller واقعی ندارند (فقط self/unwind metadata) و از منوی N/M/Q قابل دسترسی نیستند. دو تابع مردهٔ دیگر `FUN_0010596e` (`0x10596e`، اسکنر حمله ۸ جهت + اسب/پیاده، ۲۴۹۵ بایت) و `FUN_00107d82` (`0x107d82`، اسکنر امنیت مسیر قلعه که `FUN_001071b2` را صدا می‌زند، ۱۵۵۷ بایت) هم هیچ call reference ندارند.
- **پوشش همهٔ توابع خودی (Threads 20–26):** ۲۰۸ تابع در بازهٔ `0x10397a`–`0x110f6d` وجود دارد. گروه‌بندی: `0x10397a–0x10586a` ۱۲ تابع (رنگ مهره/نام مهرهٔ گرفته‌شده/سازنده/مخرب/کپی صفحه/اعمال حرکت/undo helper/دسترسی حق قلعه/گتر صفحه)؛ `0x10586a–0x108a92` ۱۵ تابع (گترهای صفحه و overlay، اسکنر حمله `FUN_0010632e`، بررسی مسیر `FUN_00107938`، پرکردن نتیجهٔ حمله `FUN_00108a92`، یافتن شاه `FUN_001089e8`، wrapperهای کیش `FUN_0010882a/10893a/108970`، داوری `FUN_00108398`، مرده‌های `0x10596e/0x107d82/0x1071b2`)؛ `0x108b60–0x10cddc` ۱۵۸ تابع شامل ۱۷ تابع وضعیت/تاریخچه/گرفته‌ها (چرخش نوبت، getterها، پارس رشتهٔ حرکت، deque تاریخچه، vector گرفته‌ها، نوشتن قالب صفحه)، ۵۳ کمک‌تابع داخلی libstdc++ برای deque/vector/pair، ۷۴ کمک‌تابع داخلی vector/string/pair (تخصیص/کپی/جابه‌جایی/درج/حذف)، و ۱۳ تابع UI/خطا/init (`set/append error`، `clear`، بنر، چاپ شکل مهره، منو، flush خطا، چاپ ردیف/وضعیت/صفحه، سازندهٔ رشتهٔ خطا `0x10cd70`، `_INIT_1` `0x10cdad`، و `0x10cddc`)؛ `0x10cdbc–0x10e25e` ۶ تابع (ایندکس وکتور گرفته‌ها `0x10cdbc`، اعتبارسنج، اعمال حرکت، بازی جدید `0x10e04a`، undo مرده، مسیر بازیکن)؛ `0x10f6fb/0x10fa2b/0x1105fc` save/load مرده و main؛ `0x110a8f–0x110f6d` ۱۶ تابع helper پس از main (مقایسه/الحاق رشته، `operator+`، helperهای chrono برای timestamp ذخیرهٔ مرده، memcmp/strlen). کل برنامه ۳۵۹ تابع دارد: ۲۰۸ خودی + ۶۹ thunk PLT + ۷۵ stub خارجی + ۶ startup/init + ۱ `_DT_FINI`.
- **ورودی‌ها و exportها (Thread 28):** `entry` در `0x103890` فقط `__libc_start_main(FUN_001105fc, ...)` را صدا می‌زند و حلقهٔ بی‌نهایت دارد. `_INIT_0` (`0x103970`) → `FUN_001038f0` (startup استاندارد)؛ `_INIT_1` (`0x10cdad`) → `FUN_0010cd70` (سازندهٔ `DAT_001163e0` و ثبت `__cxa_atexit`)؛ `_FINI_0` (`0x103930`) → `__cxa_finalize` و cleanup؛ `_DT_INIT` (`0x103000`) فقط `__gmon_start__`؛ `_DT_FINI` (`0x110fe8`) فقط return. `.init_array` در `0x115b58` شامل `0x103970` و `0x10cdad` است و `.fini_array` در `0x115b68` شامل `0x103930`. exportهای داده‌ای: `typeinfo` (`0x115b70`، RTTI برای `char const*` در `__cxa_throw`)، `stdout` (`0x116040`)، `cout` (`0x116080`)، `cin` (`0x1161a0`)، `cerr` (`0x1162c0`) و `operator+` (`0x110ca2`، الحاق رشته). globals مهم: `DAT_001163e0`/`g_error_string` در `0x1163e0`، `DAT_00116400`/`g_game_ptr` در `0x116400`، `DAT_00116408`/`g_game_over` در `0x116408`، `DAT_00116409`/`g_white_win` در `0x116409`؛ بقیهٔ `.bss` صفر/پدینگ است.
- **ردیابی تولیدکننده‌ها (Thread 29):** فلگ‌های برد/باخت فقط در `FUN_0010e25e` (`0x10e25e`) و `FUN_0010f302` (`0x10f302`) وقتی خروجی `FUN_00108398` برابر ۱ است نوشته می‌شوند؛ نوبت (`+0x102c`) در سازنده ۰ است و فقط `FUN_00108b60` از طریق `FUN_00104f58` آن را ۰↔۱ می‌کند؛ تاریخچه در `FUN_0010934a` ساخته و با `FUN_00108d28`/`FUN_0010994a` پر می‌شود؛ صفحه با `FUN_0010913c` مقدار اولیه دارد و فقط `FUN_00104f58` آن را تغییر می‌دهد؛ جدول‌ها در `FUN_00103b42` ساخته می‌شوند؛ لیست گرفته‌ها در `FUN_001093b2` ساخته و در `FUN_00104f58` با `FUN_00109772` پر می‌شود؛ متن دستورهای `system` از `.rodata` (`0x111479` و `0x1118ba..0x11193e`) می‌آید؛ متن خطای سراسری در `FUN_0010cd70` ساخته، در `FUN_0010c1b3` نوشته و در `FUN_0010c5a0` چاپ/پاک می‌شود؛ اشاره‌گر بازی را `FUN_0010e04a` (و load مرده) می‌نویسد.

### کاپابیلیتی‌های غایب (با جایی که گشتیم)

- **شبکه:** هیچ import/رشته/URL/domain/IP شبکه‌ای نیست؛ ۷۵ import بررسی شد و فقط C++ streams/string/ifstream/ofstream و libc (`system`, `usleep`, `ctime`, `memcpy/memmove/memset/memcmp`, `toupper/tolower/isupper`, allocator/exception) هست. فقط stdin/stdout و فایل محلی مرده.
- **Persistence / اجرا در راه‌اندازی مجدد:** هیچ cron/systemd/rc.local/bashrc/ld.so.preload/authorized_keys یا ثبت task نیست؛ تنها نویسندهٔ فایل، save مردهٔ `FUN_0010f6fb` است.
- **Persistence-run-later:** هیچ D-Bus/systemd/init-script/سرویس/زمان‌بندی‌شده‌ای ثبت نمی‌شود؛ `system` فقط `clear` و `echo -n` ثابت را همگام اجرا می‌کند.
- **افزایش دسترسی:** هیچ setuid/setgid/sudo/pkexec/runas/capability API یا رشته‌ای نیست.
- **اجرای فرمان خارجی:** فقط دو caller ثابت `FUN_0010c205` (`clear`) و `FUN_0010c3a1` (۱۲ دستور `echo -n` شکل مهره)؛ هیچ exec*/fork/posix_spawn/popen وارد نشده و ورودی کاربر به دستور نمی‌رسد.
- **حافظهٔ پرخطر:** `operator new/delete` طبیعی برای شیء ۰x1038 و string/vector deque؛ `memcpy/memmove/memset` فقط روی صفحه/state/بافرهای کانتینر؛ `memcmp` فقط مقایسهٔ رشته؛ هیچ mmap/mprotect/VirtualAlloc/exec-memory/ptrace/process_vm نیست.
- **رمزنگاری:** هیچ import/رشته/کلید/الگوریتم رمز/هش/Base64 نیست؛ تنها «رمزگذاری» ساده، نگاشت ASCII ردیف `67812345` است که رمزنگاری محسوب نمی‌شود.
- **ضدتحلیل:** هیچ ptrace/sysctl/prctl/getenv/`/proc`/تشخیص VM/دیباگر/تایمینگ نیست؛ `usleep(3000000)` فقط تأخیر ظاهری ربات و `ctime` فقط در timestamp ذخیرهٔ مرده است.

### برنده‌شدن و خط کامل ۴۰ حرکته (Thread 27)

شرط برد عادی: پس از حرکت چهلم سفید، `history.size()==40` (بزرگ‌تر از ۳۹) و `turn==1` می‌شود؛ `FUN_00108398` مقدار ۱ برمی‌گرداند، `FUN_0010e25e` هر دو فلگ `DAT_00116408=1` و `DAT_00116409=1` را می‌گذارد؛ main در ابتدای دور بعد پیام `Checkmate! White wins the game! (Now you only need to ... It was in every soviet ...!)` را چاپ و `exit(0)` می‌کند. رباتِ حرکت ۴۰ (`rf7→rg7`) هم چون main بعد از `FUN_0010e25e` همیشه ربات را صدا می‌زند، هنوز اجرا می‌شود و بعد main خارج می‌شود. اگر بعد از حرکت ربات حرکت سفید با مقصد/نوع موردانتظار نخواند، `FUN_00108398` مقدار ۱ می‌دهد ولی turn=0 است، پس فقط `DAT_00116408=1` می‌شود و main پیام سیاه `Checkmate! (Maybe...) But black surely wins the game!` را چاپ می‌کند.

خط کامل (شماره: مبدأ → مقصد تایپی / ورودی جدول بلوک۲ / پاسخ ربات):
1 A1→e7 / ke4 / pA3→pA2؛ 2 H1→d8 / pd5 / pC3→pC2؛ 3 E7→c2 / kc7 / qa8→qd7؛ 4 D8→h1 / ph6 / qb8→qa7؛ 5 H1→b8 / pb5 / qc8→qa7؛ 6 C2→c8 / kc5 / qf8→qa7؛ 7 B8→h6 / ph3 / qf8→qa7؛ 8 C8→a3 / ka8 / qh8→qa1؛ 9 A3→d8 / kd5 / qg8→qg4؛ 10 D8→e2 / ke7 / pe3→pe1؛ 11 H6→h1 / ph6 / rb7→rg1؛ 12 H1→e5 / pe2 / rh7→rb1؛ 13 E5→c8 / pc5 / ke8→ka1؛ 14 E2→e5 / ke2 / qa7→qb1؛ 15 C8→b8 / pb5 / qg4→qb2؛ 16 E5→h1 / kh6 / ka1→ka2؛ 17 B8→a1 / pa6 / nh5→nc1؛ 18 H1→c5 / kc2 / nb5→nc2؛ 19 A1→c6 / pc3 / ka2→ka1؛ 20 C5→f8 / kf5 / qd7→qa2؛ 21 C6→g1 / pg6 / nf5→nc3؛ 22 G1→h6 / ph3 / nd5→nb3؛ 23 F8→g4 / kg1 / na5→na3؛ 24 H6→h1 / ph6 / ba6→bd4؛ 25 H1→f4 / pf1 / bb6→bd3؛ 26 G4→b4 / kb1 / bd6→bd2؛ 27 F4→h1 / ph6 / be6→bd1؛ 28 B4→e7 / ke4 / bf6→bc4؛ 29 H1→g1 / pg6 / bg6→ba4؛ 30 E7→e2 / ke7 / qb1→qa8؛ 31 E2→b3 / kb8 / qa2→qh8؛ 32 B3→f4 / kf1 / qb2→qh1؛ 33 G1→d3 / pd8 / ka1→kh1؛ 34 D3→g3 / pg8 / kh1→ka8؛ 35 F4→h1 / kh6 / ka8→kh8؛ 36 G3→c8 / pc5 / kh8→kc7؛ 37 H1→g5 / kg2 / kc7→kh4؛ 38 G5→d7 / kd4 / kh4→kd6؛ 39 C8→h2 / ph7 / kd6→kc3؛ 40 D7→c3 / kc8 / rf7→rg7.
(نسخهٔ فشردهٔ مقصدها همان خط ابتدای گزارش است.)

تله‌ها و حالت‌های خاص: ستون مقصد حتماً lowercase؛ تایپ ردیف `0` هم به کاراکتر جدولی `5` نگاشت می‌شود ولی در محاسبهٔ ایندکس `0x31` کم می‌شود و ایندکس `-1` می‌دهد (دسترسی خارج از صفحه) پس برای ردهٔ ۸ باید `8` زد نه `0`؛ در مسیر bypass، Validator کامل اجرا نمی‌شود و در نتیجه ارتقای پیاده/قلعه/en-passant هم بررسی نمی‌شوند و پرچم‌ها صفر می‌مانند (مثلاً پیادهٔ سفید در حرکت ۲ به D8 می‌رود ولی ارتقا نمی‌گیرد و `P` می‌ماند)؛ اگر در حرکت ۴۰ (وقتی ۳۹ جفت در تاریخچه است) هر M نامعتبر/ردشده بزنید، چون نوبت روی ۰ می‌ماند و main باز هم ربات را صدا می‌زند، ربات با `FUN_00108d28` یک جفت اضافه می‌کند (اندازه ۴۰) و `FUN_00104f58` نوبت را ۱ می‌کند؛ بعد داوری `n=40, turn=1` را می‌بیند و سفید را برنده می‌کند. `Q` فقط خارج می‌شود و `N` بازی را ریست می‌کند و این ترفند را نمی‌دهند.

### جمع‌بندی داوری نهایی (Thread 30)

جمع‌بندی: **Benign Game**. هیچ‌کدام از نشانه‌های malicious (اجرای payload پنهان، persistence/سرقت/شبکه/دسترسی بدون رضایت) یا potentially unwanted (فریب/عدم رضایت کاربر) دیده نشد؛ رفتار با هویت «Really Bad Chess» می‌خواند. تنها نکتهٔ «عجیب» بازی، منطق اسکریپتی برد/باخت و جدول‌های پنهان و مسیرهای مردهٔ save/load/undo است که همه در خود کد بازی‌اند و بدافزاری نیستند.

## Confidence

High — همهٔ ۳۰ Thread با معیارهای Verify تأیید شدند؛ کد تولیدکنندهٔ مقادیر کلیدی و رشته‌ها/ثابت‌ها پس از خواندن skill بازبینی شد، همهٔ Must-existها در دیتابیس annotation دارند و هیچ TODO/Assumption بازی باقی نمانده است. (اصلاحات دو مورد ماسک منو و برچسب‌ها در حین Verify انجام و ثبت شد.)

## Evidence with addresses

- `0x1115e8` — خط بنر ASCII عنوان Really Bad Chess — bookmark `Note` category `Identity`.
- `0x111480` — خط بالای بنر محصول — bookmark `Note` category `Identity`.
- `0x1114f8` — خط قاعدهٔ `||****...||` بنر — bookmark `Note` category `Identity`.
- `0x111479` — رشتهٔ ثابت `clear` برای `system` — pre/post comments at `0x10c205`.
- `0x1118ba`..`0x11193e` — دوازده رشتهٔ ثابت `echo -n <glyph>` — pre/post comments at `0x10c3a1`; read-memory verified.
- `0x112230` — پیام برد سیاه — read-memory; main bookmark at `0x1105fc`.
- `0x112268` — پیام برد سفید — read-memory; main bookmark at `0x1105fc`.
- `0x1105fc` — main/حلقهٔ منو و منفی‌های capability — Finding bookmark + pre comment.
- `0x11065e` — بررسی فلگ `DAT_00116408` و انتخاب `DAT_00116409` — Finding bookmark.
- `0x11077b` — جامپ‌ماسک فقط M/m,N/n,Q/q — Finding bookmark.
- `0x10397a` — گروه ۱۲ تابع اولیه — Finding coverage bookmark + comments.
- `0x103b42` — سازنده/چیدمان/۳ جدول ۴۰تایی/بلوک۲ — Finding bookmark + post comment.
- `0x10913c` — قالب اولیهٔ صفحه — Finding bookmark + pre/post comments.
- `0x109ad4` — no-op helper — Finding bookmark.
- `0x104dea` — مخرب شیء بازی — Finding bookmark + pre comment.
- `0x104f22` — کپی ۰x40 بایتی صفحه — Finding bookmark + pre comment.
- `0x10934a` — سازندهٔ deque تاریخچه در `+0x40` — Finding bookmark.
- `0x1093b2` — سازندهٔ vector گرفته‌ها در `+0x90/+0xa8` — Finding bookmark.
- `0x10e04a` — سازندهٔ بازی جدید/نوشتن `DAT_00116400` — Finding bookmark + pre/post comments.
- `0x104f58` — تغییردهندهٔ اصلی صفحه/گرفته‌ها/رکوردها/نوبت — pre/post comments.
- `0x10586a` — گروه ۱۵ تابع میانی و board getter — Finding coverage bookmark + pre comments.
- `0x10e25e` — مسیر بازیکن و bypass + خط برد ۴۰ حرکته — Finding bookmark + pre/post comments + decomp line comments.
- `0x10e98a` — سایت مقایسهٔ رشته/رمزگذاری ردیف — Finding bookmark.
- `0x10cddc` — اعتبارسنج کامل شطرنج — Finding bookmark + pre comment + line comments.
- `0x10dcd1` — اعمال حرکت/پیام‌ها/throw — Finding bookmark + pre comment + line comments.
- `0x108398` — داوری برد/باخت + خط ۴۰ حرکته — Finding bookmark + pre/post comments + line comments.
- `0x10f302` — ربات اسکریپتی/جدول‌ها/اعمال کور — Finding bookmark + pre/post comments + line comments.
- `0x10e0d1` — undo مرده — Finding bookmark + pre comment + label `undo_last_move_dead`.
- `0x10596e` — اسکنر حملهٔ مرده — Finding bookmark + pre comment + label `dead_attack_scanner`.
- `0x107d82` — اسکنر مسیر قلعهٔ مرده — Finding bookmark + pre comment + label `dead_castling_path_scanner`.
- `0x10f6fb` — save مرده — Finding bookmark + pre comment + label `save_game_dead`.
- `0x10fa2b` — load مرده — Finding bookmark + pre comment + label `load_game_dead`.
- `0x108b60` — گروه ۱۷ تابع وضعیت/دکانتینر — Finding coverage bookmark + comments.
- `0x1090e6` — گروه ۵۳ کمک‌تابع deque/vector/pair — Finding coverage bookmark.
- `0x10ade9` — گروه ۷۴ کمک‌تابع vector/string — Finding coverage bookmark.
- `0x10c1b3` — گروه ۱۳ تابع UI/خطا/init — Finding coverage bookmark + pre comments.
- `0x10cdbc` — تابع ایندکس وکتور گرفته‌ها و گروه ۶ تابعی — Finding bookmark + pre comment.
- `0x110a8f` — گروه ۱۶ helper پس از main — Finding coverage bookmark + pre comments همهٔ توابع.
- `0x110a8f`..`0x110f6d` — ۱۶ helper رشته/chrono/memcmp — pre comments per address.
- `0x103890` — entry/init/fini/exportها — bookmarks `Survey` (خلاصهٔ نهایی), `Coverage`, `Verdict`, `Finding`، pre comment؛ entry body verified.
- `0x111000` — audit .rodata — bookmark `Coverage` category.
- `0x1163e0` — `g_error_string` — label + pre comment.
- `0x116400` — `g_game_ptr` — label + pre comment.
- `0x116408` — `g_game_over` — label + pre comment.
- `0x116409` — `g_white_win` — label + pre comment.
- `0x116040` / `0x116080` / `0x1161a0` / `0x1162c0` — stdout/cout/cin/cerr — pre comments (exports).
- `0x115b70` — typeinfo — pre comment.
- `0x110ca2` — export operator+ — pre comment.
- `0x103000` / `0x103930` / `0x103970` / `0x110fe8` / `0x10cdad` — _DT_INIT/_FINI_0/_INIT_0/_DT_FINI/_INIT_1 — pre comments.
- `0x10c205` / `0x10c3a1` / `0x10c57c` / `0x10c5a0` / `0x10c853` / `0x10ccce` / `0x10c21f` — UI و system callers — pre comments.

## Ruled out

- **برد با شطرنج معمولی/کیش مات واقعی** — داوری `FUN_00108398` در `0x108398` به جای کیش/مات، جدول بلوک۲ و `find`/کاراکتر اول حرکت را چک می‌کند؛ هشدارهای کیش در `0x10893a` فقط `(but who cares)` هستند.
- **بدافزار / payload پنهان / شبکه / persistence / privilege / رمزنگاری / ضدتحلیل** — نبودِ import/رشته و بررسی کد در `0x105fc`، `0x10c205`، `0x10c3a1`، `0x10f6fb`، `0x10fa2b` و همهٔ توابع خودی؛ فقط دستورهای ثابت `clear`/`echo` در `0x10c205`/`0x10c3a1`.
- **Save/Load/Undo قابل دسترسی** — ماسک منوی `0x11077b` فقط M/N/Q؛ هیچ caller واقعی برای `0x10e0d1`، `0x10f6fb`، `0x10fa2b` نیست (فقط metadata).
- **رمزنگاری/دیکود پنهان پیچیده** — هیچ crypto import/string نیست؛ جدول‌ها در `0x103b42` به‌صورت literal plaintext ساخته می‌شوند و نگاشت `67812345` فقط حساب ASCII در `0x10e25e` است.
- **ستون مقصد با حرف بزرگ** — رشتهٔ مقایسه در `0x10e25e` کاراکتر خام ستون را می‌گیرد و جدول `0x103b42` حروف کوچک دارد؛ پس حروف بزرگ bypass را از دست می‌دهند.
- **حرکت ردیف ۰ به‌عنوان راه جایگزین سالم** — `0x10e25e` ردیف ۰ را می‌پذیرد ولی `-0x31` ایندکس `-1` می‌دهد؛ دسترسی خارج از محدوده است.

## Assumptions

- **پوشش کامل خط‌به‌خط توابع خودی/داده‌های پنهان/مسیرهای مرده و هدف واحد `/ReallyBadChess`** — retired: confirmed at `0x103890` (کتابخانه‌ها/PLT/runtime طبق Scope گروه‌بندی شدند).

## Open threads

none

## Database state

- Checked in: failed twice — first: `Error: Checkin failed: Attempted to release domain object with unknown consumer: {}`; retry same args: `Error: Program has no changes since checkout: /ReallyBadChess`
- Summary bookmark: Note, category Survey, at `0x00103890` (خلاصهٔ نهایی جایگزین متن Survey قبلی شد)
- Workspace `C:\Users\solcoteh\Documents\Default Project\reva-analysis\ReallyBadChess`: `brief.md`, `plan.md`, `ledger.md`, `threads/01-identity.md` … `threads/30-verdict.md`, `report.md`.
