# Thread 28-entry-points: Is every entry point and export body read?

## Thread report

1. Answer: Yes. `entry` (`0x103890`) calls `__libc_start_main(FUN_001105fc, ...)` and loops; `_INIT_0` (`0x103970`) calls standard startup `FUN_001038f0`, `_INIT_1` (`0x10cdad`) calls global error-string constructor `FUN_0010cd70`, `_FINI_0` (`0x103930`) finalizes/destroys globals, `_DT_INIT` (`0x103000`) only calls `__gmon_start__`, `_DT_FINI` (`0x110fe8`) returns immediately. Exports also include string helper `operator+` (`0x110ca2`) and standard data exports `typeinfo` (`0x115b70`), `stdout` (`0x116040`), `cout` (`0x116080`), `cin` (`0x1161a0`), `cerr` (`0x1162c0`); none hides non-standard behavior.
2. Confidence: High — every entry/export body and ELF init/fini arrays were read.
3. Evidence:
   - `0x00103890` — `entry` (38 B): `__libc_start_main(FUN_001105fc,param_2,&stack0x8,0,0,param_1,auStack_8); do {} while(true);` main pointer is `FUN_001105fc`.
   - `0x00103000` — `_DT_INIT` (27 B): `if (__gmon_start__) __gmon_start__(); return;`.
   - `0x00103930` — `_FINI_0` (54 B): if guard byte `DAT_001163d0==0` calls `__cxa_finalize(0x116008)`, `FUN_001038c0()`, sets guard=1, return.
   - `0x00103970` — `_INIT_0` (9 B thunk): calls `FUN_001038f0()` (standard frame_dummy/register_tm_clones startup).
   - `0x0010cdad` — `_INIT_1` (15 B): calls `FUN_0010cd70()` which constructs global `std::string DAT_001163e0` and registers `__cxa_atexit` destructor with dso handle `0x116008`.
   - `0x00110fe8` — `_DT_FINI` (13 B): return only.
   - `0x00110ca2` — exported `operator+` (184 B): string operator+(char const*, string const&) helper calling `0x110acf`/`0x110db9`/`0x109ad4`; used in save/load messages.
   - `0x00115b70` — data export `typeinfo` (ELF copy relocation, libstdc++ typeinfo for char const*; used as exception typeinfo in `0x10dcd1` `__cxa_throw`).
   - `0x00116040` — `stdout` (8 B libc copy relocation; `fflush` target in main/`0x10c3a1`/`0x108398`).
   - `0x00116080` — `cout` (272 B std::ostream; all UI writes).
   - `0x001161a0` — `cin` (280 B std::istream; getline input for menu/move/save/load).
   - `0x001162c0` — `cerr` (272 B std::ostream from libstdc++; no own-code game reference found).
   - ELF arrays via `readelf -x`: `.init_array` at `0x115b58` = `[0x103970, 0x10cdad]` (`_INIT_0`, `_INIT_1`); `.fini_array` at `0x115b68` = `[0x103930]` (`_FINI_0`).
4. Database writes:
   - `0x00103890` — bookmark `Note` category `Finding` — entry/init arrays/DT_INIT/DT_FINI finding.
   - `0x00103890`, `0x00103000`, `0x00103930`, `0x00103970`, `0x00110fe8`, `0x00110ca2`, `0x00115b70`, `0x00116040`, `0x00116080`, `0x001161a0`, `0x001162c0` — pre comments classifying each entry/export and its role (plus existing `_INIT_1` comment at `0x10cdad`).
5. Assumptions created or retired: none.
6. New threads: none.
