# Thread 26-own-code-coverage-audit: Is every one of the program's own-code functions and every hidden data/global value accounted for, with no small part left unexamined?

## Thread report

1. Answer: Yes. Reva reports 359 functions total: 208 in own-code range `0x10397a`–`0x110f6d` (100% mapped to threads/reports and database bookmarks/comments), plus 69 PLT thunks in `0x103020`–`0x10388f`, 75 external import placeholder stubs at `0x117000+`, 6 pre-own startup/init functions (`entry`, `_DT_INIT`, `_FINI_0`, `_INIT_0`, etc.), and 1 post-own `_DT_FINI` at `0x110fe8`; no unaccounted function remains. All data in `.rodata` `0x111000`–`0x11236c`, `.data` `0x116000`–`0x116027`, and `.bss` `0x116040`–`0x11640f` is accounted for, including the three 40-entry hidden tables embedded in the heap game object (not static data).
2. Confidence: High — Reva `get-functions` count/list compared against inventory, every address mapped, and memory blocks/strings/globals read.
3. Evidence:
   - Coverage counts — `get-functions` all 359: own 208; PLT 69; external stubs 75; pre-own startup/init 6; post-own `_DT_FINI` 1.
   - Own code thread map:
     - `0x10397a`–`0x10586a` — 12 functions (thread 20; bookmark at `0x10397a`): `0x10397a,0x1039a8,0x1039cc,0x1039f0,0x103b42,0x104dea,0x104f22,0x104f58,0x1053c2,0x105812,0x10582c,0x10586a`.
     - `0x10586a`–`0x108a92` — 15 functions (thread 21; bookmark at `0x10586a`): `0x10586a,0x1058a0,0x1058d4,0x10596e,0x10632e,0x1071b2,0x1078f6,0x107938,0x107d82,0x108398,0x10882a,0x10893a,0x108970,0x1089e8,0x108a92`.
     - `0x108b60`–`0x10cddc` — 158 functions (thread 22; bookmarks at `0x108b60` 17 game/container functions, `0x1090e6` 53 libstdc++ deque/vector/pair helpers, `0x10ade9` 74 libstdc++ vector/string helpers, `0x10c1b3` 13 UI/error/init functions; `0x10cdbc` in thread 23): includes `0x10c5ef` row printer, `0x10c853` status, `0x10ccce` board, `0x10cd70` global string ctor, `0x10cdad` `_INIT_1`.
     - `0x10cdbc`–`0x10e25e` — 6 functions (thread 23; bookmark at `0x10cdbc`): `0x10cdbc,0x10cddc,0x10dcd1,0x10e04a,0x10e0d1,0x10e25e`.
     - `0x10f6fb`, `0x10fa2b`, `0x1105fc` — dead save/load + main (threads 19/24; bookmarks at those addresses).
     - `0x110a8f`–`0x110f6d` — 16 post-main helpers (thread 25; bookmark at `0x110a8f`).
   - Own data:
     - `.rodata 0x111000–0x11236c` — banner lines `0x111480`–`0x1118a7`; glyph echo commands `0x1118ba`–`0x11193e`; `clear` at `0x111479`; menu at `0x111a10`; board style constants `0x111a37`/`0x111a4c`; player/validator/path/error strings; undo `0x111db0`; save/load prompts/errors `0x112028`–`0x112229`; Black win `0x112230`; White win `0x112268`; `Type here: ` `0x1122c0`; invalid option `0x1122d0`; bot thinking `0x112320`; libstdc++ exception/RTTI strings; no hidden blob/key/URL.
     - `.data 0x116000–0x116027` — zero qword at `0x116000`; `__dso_handle` self-pointer `0x116008` (used by `FUN_0010cd70` `__cxa_atexit`); iostream/runtime pointers `0x116010`, `0x116018` (typeinfo `0x115b70`), `0x116020` (`0x1171f8`).
     - `.bss 0x116040–0x11640f` — `stdout` `0x116040`; `cout` `0x116080` (272 B); `cin` `0x1161a0` (280 B); `cerr` `0x1162c0` (272 B); global `std::string DAT_001163e0` error buffer at `0x1163e0` (24 B); `DAT_00116400` game pointer at `0x116400`; `DAT_00116408` game-over flag at `0x116408`; `DAT_00116409` White-win selector at `0x116409`; remaining bytes zero/padding.
     - Hidden game tables — 120 `std::string`s embedded in heap object: block1 +0xc0, block2 +0x5c0, block3 +0xac0 (each 40×0x20 = 0x500); no other hidden table.
4. Database writes:
   - `0x00103890` — bookmark `Note` category `Coverage` — full 359-function/208-own-function/container-thread map and data/global audit.
   - `0x00111000` — bookmark `Note` category `Coverage` — rodata string/data-item audit and no-hidden-table confirmation.
5. Assumptions created or retired: none.
6. New threads: none.
