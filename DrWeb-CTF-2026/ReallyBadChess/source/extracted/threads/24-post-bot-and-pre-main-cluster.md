# Thread 24-post-bot-and-pre-main-cluster: What do 0x0010f6fb, 0x0010fa2b, 0x001105fc (main, already covered) and functions before main do — are 0x0010f6fb/0x0010fa2b dead save/load/setup code or reachable bot helpers?

## Thread report

1. Answer: `FUN_0010f6fb` (`save_game_dead`) and `FUN_0010fa2b` (`load_game_dead`) are completely dead save/load/setup functions with zero real callers (only self/unwind metadata), not reachable from main, bot, or menu; `FUN_001105fc` is main (already fully covered in thread 13). No function between bot `FUN_0010f302` and main `FUN_001105fc` other than these two exists, and neither is called by bot or imports.
2. Confidence: High — both bodies, caller queries, menu parser, and main call graph were read.
3. Evidence:
   - `0x0010f6fb` (691 B) — dead save: prompt `Type file name to be saved (no extension): ` (`0x112028`), getline filename, append `.dat`, `std::ofstream(name,0x10)`; if not open queue `Error creating file! Save failed\n`; else get `system_clock::now()`, convert via `FUN_00110b03`/`FUN_00110eed` chrono helpers to `time_t`, write `"[Chess console] Saved at: "` (`0x112059`) + `ctime(...)`, then for each history deque element write `"<white> | <black>\n"`, close, queue `"Game saved as "+filename` (`0x112078`); no callers.
   - `0x0010fa2b` (2179 B) — dead load: prompt `Type file name to be loaded (no extension): ` (`0x1120b0`), append `.dat`, `std::ifstream(name,8)`; on failure queue `"Error loading "+filename+". Creating a new game instead\n"` (`0x1121d1`) and construct fresh game; on success allocate fresh game via `operator_new`+`FUN_00103b42`, skip header lines, split move lines with delimiters at `0x1120df`/`0x1120e2`, parse coords with `FUN_00108c08`, verify all 0..7, validate each side with `FUN_0010cddc`, validate promotion Q/R/N/B, queue errors `invalid lines` (`0x1120e8`), `invalid moves` (`0x112130`), `invalid promotion` (`0x112178`) and recreate fresh game on failure; on success apply each move via `FUN_00108d28`+`FUN_0010dcd1(...,0)` and queue `"Game loaded from "+filename` (`0x1121bf`); no callers.
   - `0x001105fc` — main (thread 13): calls only `FUN_0010c205`, `FUN_0010c21f`, `FUN_0010c5a0`, `FUN_0010c57c`, `FUN_0010c853`, `FUN_0010ccce`, `FUN_0010e04a`, `FUN_0010e25e`, `FUN_0010f302`, `FUN_00108b9c`, `FUN_00109ad4`; never calls save/load/undo.
   - cross-refs — `0x10f6fb`/`0x10fa2b` totalFromCount 0; only analysis INDIRECTION/data refs from unwind/LSDA metadata (`0x112984`/`0x11298c` calls? Actually metadata addresses 0x112984/0x11298c and 0x114418/0x114440 in unwind tables), no call instruction.
   - `0x10f302` — bot code calls `0x10586a`, `0x108398`, `0x10893a`, `0x108bb6`, `0x108d28`, `0x1098ee`, `0x10dcd1`; not save/load.
4. Database writes:
   - `0x0010f6fb` — bookmark `Note` category `Finding` + pre comment — dead save implementation, full prompt/format/error flow, unreachable (existing from threads 09/11/19).
   - `0x0010fa2b` — bookmark `Note` category `Finding` + pre comment — dead load implementation, parsing/validation/apply/error flow, unreachable (existing from threads 09/11/19).
   - `0x001105fc` — existing comprehensive Finding bookmark + pre comment — main loop call graph/negative capabilities (threads 02-13).
5. Assumptions created or retired: none.
6. New threads: none.
