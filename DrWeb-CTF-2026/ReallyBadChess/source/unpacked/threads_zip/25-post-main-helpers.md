# Thread 25-post-main-helpers: What does every own-code function after main (0x00110a8f-0x00110f6d) do, and how does main use them for output, coordinate conversion, board printing and win/loss text?

## Thread report

1. Answer: The 16 functions after main are compiler-inlined/outlined `std::string` comparison/concatenation wrappers and `std::chrono` timestamp helpers. `FUN_00110c1a` (string equality via memcmp) is used by player move bypass; `FUN_00110bcf` (append-string) and `FUN_00110ca2`/`FUN_00110db9` (string operator+) are used by save/load/error messages; `FUN_00110f6d`/`FUN_00110d8d` are string-vs-char* compare/not-equal helpers; `FUN_00110b03` plus tiny `0x110b64/0x110b79/0x110b98/0x110bae/0x110aee/0x110eed` convert `system_clock::now()` to seconds for `ctime` in the dead save; `FUN_00110a8f`/`0x110acf` wrap `memcmp`/`strlen`. They implement no game state mutation, extra menu, or network/crypto logic.
2. Confidence: High — all 16 bodies were read and each caller/callee was traced.
3. Evidence:
   - `0x00110a8f` (64 B) — if length==0 return 0 else `memcmp(p1,p2,len)`; used by `0x110c1a` and `0x110f6d` equality helpers.
   - `0x00110acf` (30 B) — calls `strlen(param_1)`, discards result; used by `0x110ca2`/`0x110f6d`.
   - `0x00110aee` (21 B) — returns `*(uint64*)param_1`; chrono tick getter.
   - `0x00110b03` (97 B) — chrono helper: `FUN_00110b64` -> `FUN_00110b79` -> `FUN_00110b98(FUN_00110eed(...))`; converts `system_clock::now()` timepoint for `ctime` in dead save (`0x10f6fb` line33).
   - `0x00110b64` (21 B) — returns `*param_1`; `0x00110b98` (21 B) — same dereference; `0x00110bae` (33 B) — `*p1=*p2` copy; `0x00110eed` (128 B) — `FUN_00110aee(param_1)/1000000000` seconds and copy via `0x110bae`.
   - `0x00110bcf` (75 B) — `std::string::append(param_2)` then copies result using `0x110edb`; queue error/message string; called by `0x10dcd1`, `0x10f6fb`, `0x10fa2b`.
   - `0x00110c1a` (136 B) — string equality: compares `size()`, then `FUN_00110a8f(dataA,dataB,size)==0` returns 1; called by player `FUN_0010e25e` line191 for expected-move match.
   - `0x00110ca2` (184 B) — exported symbol `operator+` (std::string operator+(char const*, string const&)); calls `0x110acf`, `0x110db9`, `0x109ad4`; used for `"Game saved as "+filename` / `"Game loaded from "+filename`.
   - `0x00110d8d` (44 B) — returns `FUN_00110f6d(...) ^ 1` = string != char*; used by load delimiter checks.
   - `0x00110db9` (240 B) — operator+ implementation: constructs result, `reserve`, appends `param_2` and `param_4`; called only by `0x110ca2`.
   - `0x00110edb` (18 B) — identity return `param_1`; used by `0x110bcf`.
   - `0x00110f6d` (123 B) — string equality vs char*: size check via `strlen` (`0x110acf`), then `memcmp` (`0x110a8f`); returns 1 if equal; used by `0x110d8d`.
4. Database writes:
   - `0x00110a8f` — bookmark `Note` category `Finding` — grouping coverage list for all 16 post-main helpers and roles.
   - (Each of the 16 functions `0x110a8f`..`0x110f6d` already has a pre comment from thread 13; main `0x1105fc` has comprehensive Finding/comment.)
5. Assumptions created or retired: none.
6. New threads: none.
