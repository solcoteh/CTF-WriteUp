# Thread 19-dead-save-load-undo: Which functions implement save/load/undo (and any other unreachable code), are they reachable from `main`'s menu, and could they alter history/win state?

## Thread report

1. Answer: Five own-code functions have zero real callers: dead attack scanner `FUN_0010596e` (2495 B), dead castling-path scanner `FUN_00107d82` (1557 B), dead undo `FUN_0010e0d1` (253 B, plus its exclusive helpers `FUN_001053c2`/`FUN_00105812`), dead save `FUN_0010f6fb` (691 B), and dead load `FUN_0010fa2b` (2179 B). Main's menu jump table accepts only `M/m`, `N/n`, `Q/q`, so none is reachable from any user command, startup/init array, export, or function-pointer table (only `.eh_frame` unwind metadata references them). The save/load/undo code could alter history/win state if invoked directly (load replays validated moves through `FUN_00108d28`/`FUN_0010dcd1`), but there is no path to invoke it normally.
2. Confidence: High — all five bodies, caller/cross-reference queries, init arrays/exports, and the main one-character jump table were checked.
3. Evidence:
   - `0x0010596e` — 2495 B attack/line scanner over 8 directions plus knight/pawn checks per color (queries opponent Q/R/B/K/P); cross-refs `to` are only `0x11240c`/`0x112db0` unwind/FDE metadata (not calls); no callers.
   - `0x00107d82` — 1557 B castling path-safety scanner over intermediate squares calling `FUN_001071b2` (first piece color/Q-R test), throws/errors on invalid direction; cross-refs only `0x112434`/`0x112e50` unwind metadata; no callers.
   - `0x0010e0d1` — undo command: `FUN_00105812(game)` returns byte `game+0x1000` (last-move-done flag); 0 -> global error `"Undo is not possible now!\n"` (`0x111db0`), else calls `FUN_001053c2` (undo last move: parse last move, restore source piece incl. promotion, toggle turn, restore captured piece from +0x90/+0xa8 or en-passant square, undo castling record +0x1010, clear flags +0x1000/+0x1001/+0x1004/+0x1010/+0x1024/+0x1030, pop history via `FUN_00108fc8`) then error `"Last move was undone\n"`.
   - `0x0010f6fb` — save: prompt `0x112028`, getline filename, append `.dat`, `std::ofstream(name,0x10)`, on failure error `"Error creating file! Save failed\n"`, otherwise `system_clock::now()` -> `FUN_00110b03` -> `ctime` header `"[Chess console] Saved at: "` (`0x112059`), loops history pairs writing `"<white> | <black>\n"`, closes, sets message `"Game saved as "+filename` (`0x112078`, suffix `0x111e77`).
   - `0x0010fa2b` — load: prompt `0x1120b0`, append `.dat`, `std::ifstream(name,8)`; failure sets error `"Error loading "+filename+". Creating a new game instead\n"` (`0x1121d1`, `0x112...`); success allocates fresh `0x1038` game `FUN_00103b42`, skips header lines, splits move lines at delimiters (`0x1120df`,`0x1120e2`), parses coordinates with `FUN_00108c08`, checks both ranges 0..7, validates each side with `FUN_0010cddc`, handles promotion Q/R/N/B, errors `"invalid lines"` (`0x1120e8`), `"invalid moves"` (`0x112130`), `"invalid promotion"` (`0x112178`), applies via `FUN_00108d28`+`FUN_0010dcd1` with `param6=0`, then sets `"Game loaded from "+filename` (`0x1121bf`).
   - `0x001105fc` — menu parser at `0x1105fc` decomp lines 56–108 / jump table `0x11077b`: masks only Q/q (`0x1000000010`), M/m (`0x100000001`), N/n (`0x200000002`); no command for save/load/undo; init arrays contain only entry/INIT_0/INIT_1/FINI.
   - caller/reference queries — `FUN_0010596e`, `FUN_00107d82`, `FUN_0010e0d1`, `FUN_0010f6fb`, `FUN_0010fa2b`: `totalFromCount=0`, `referencesTo` only analysis INDIRECTION/data in `.eh_frame`-like metadata, no call references.
4. Database writes:
   - `0x0010596e` — bookmark `Note` category `Finding` + label `dead_attack_scanner` + pre comment — dead attack scanner, no callers/unreachable.
   - `0x00107d82` — bookmark `Note` category `Finding` + label `dead_castling_path_scanner` + pre comment — dead castling-path scanner, no callers/unreachable.
   - `0x0010e0d1` — bookmark `Note` category `Finding` + label `undo_last_move_dead` + pre comment — dead undo command, flag check/error/`FUN_001053c2`, no callers.
   - `0x0010f6fb` — bookmark `Note` category `Finding` — dead save implementation, full format/prompt/error flow (updated with dead finding).
   - `0x0010fa2b` — bookmark `Note` category `Finding` — dead load implementation, validation/format flow (updated with dead finding).
   - `0x0011077b` — bookmark `Note` category `Finding` — menu parser masks; only N/M/Q reachable.
5. Assumptions created or retired: none.
6. New threads: none.
