# Thread 29-producers: Is every reported value traced to its producer (win/lose flags, turn, history count, board cells, table entries, captured lists, command text for `system`, initial board)?

## Thread report

1. Answer: Every reported value has a traced producer: win/lose flags `DAT_00116408`/`DAT_00116409` are BSS zero-initialized then written only by `FUN_0010e25e` (player) and `FUN_0010f302` (bot) when verdict `FUN_00108398` returns 1; turn `game+0x102c` starts 0 in constructor and is toggled only by `FUN_00108b60` via `FUN_00104f58`; history count comes from the deque at `game+0x40` built by `FUN_0010934a` and written via `FUN_00108d28`/`FUN_0010994a`; board cells start as literal 64 bytes from `FUN_0010913c` copied to `game+0xfc0` in constructor and are mutated only by `FUN_00104f58`; the 120 table strings are literal `std::string` constructions in `FUN_00103b42`; captured lists `+0x90/+0xa8` are constructed by `FUN_001093b2` and pushed in `FUN_00104f58` via `FUN_00109772`; `system` command text is static `.rodata` (`clear` at `0x111479`, twelve echo glyphs at `0x1118ba`–`0x11193e`) produced into `FUN_0010c205`/`FUN_0010c3a1`; error text `DAT_001163e0` is constructed at startup by `FUN_0010cd70`, set by `FUN_0010c1b3` and printed/reset by `FUN_0010c5a0`.
2. Confidence: High — every producer and writer site was read and cross-linked to its readers/sinks.
3. Evidence:
   - `0x00116408` / `0x00116409` — BSS initial 0; writers `0x0010e25e` lines 341–345 (`DAT_00116408=1`; `DAT_00116409=1` only when turn!=0) and `0x0010f302` lines 77–81 (same pattern); readers `0x001105fc` main lines 30–45; verdict producer `0x00108398`.
   - `game+0x102c` turn — constructor `0x00103b42` line 146 writes 0; `0x00108b60` lines 5–10 toggles 0↔1; called from `0x00104f58` line 100 only after a move; readers `0x00108bb6`/`0x00108bce` and player/validator/verdict/bot.
   - `game+0x40` history deque — constructed `0x0010934a`→`0x001094c4` (`std::deque<pair<string,string>>`, 0x50 bytes); appended/updated by `0x00108d28` (turn0 push `{move,""}`, turn1 copy last pair+replace second string+pop/push), `0x0010994a` push_back, `0x00109a4a` pop_back, `0x00108fc8` undo pop; size read by `0x001098ee`, element by `0x0010991c`.
   - `game+0xfc0` live board — initial 64 constant bytes written by `0x0010913c` to template `game+0x00` (K idx0, P idx7, spaces row1, 'p' rows2–3, 'n' row4, 'b' row5, 'r' row6, `qqqqkqqq` row7), then `memcpy(game+0xfc0,game,0x40)` in `0x00103b42` line 154; sole mutator `0x00104f58` (board writes lines 240/261/265/269/274/277 plus records); readers `0x0010586a`/`0x001058a0`/`0x001058d4`; copy helper `0x00104f22` unused.
   - Hidden tables +0xc0/+0x5c0/+0xac0 — 120 literal `std::string` constructors in `0x00103b42` lines 19–144; block1/block3 read by `0x0010f302` lines 35/37; block2 read by `0x0010e25e` line 191 and `0x00108398` lines 26–38.
   - Capture lists +0x90/+0xa8 — `std::vector<char>` constructed by `0x001093b2`; pushed by `0x00104f58` via `0x00109772` on captures/en-passant; size read by `0x0010b312`, elements by `0x0010cdbc` (status display `0x0010c853`), back/pop by `0x0010983e`/`0x001098a4` (undo).
   - `system` command text — `"clear"` at `0x111479` (consumer `0x0010c205` line5); echo commands at `0x1118ba` (`♟`), `0x1118c6` (`♞`), `0x1118d2` (`♝`), `0x1118de` (`♜`), `0x1118ea` (`♛`), `0x1118f6` (`♚`), `0x111902` (`♙`), `0x11190e` (`♘`), `0x11191a` (`♗`), `0x111926` (`♖`), `0x111932` (`♕`), `0x11193e` (`♔`) consumed by `0x0010c3a1`.
   - `DAT_001163e0` global error string — constructed `0x0010cd70` (called by `_INIT_1` `0x0010cdad`), `__cxa_atexit` destructor at `0x116008`; setter `0x0010c1b3`, append helper `0x0010c1dc` (uncalled), flush/reset `0x0010c5a0`; global at `0x1163e0`.
   - `DAT_00116400` game pointer — BSS initial 0; writer `0x0010e04a` (main N) and dead load `0x0010fa2b`; reader main/all game functions.
   - Win/lose text — static `.rodata` `0x112230` (Black) and `0x112268` (White), selected in main by `DAT_00116409`; no dynamic producer.
   - `FUN_00108398` — producer of verdict value 0/1 from `history.size()`, block2 `entry[0..2]` decode, and `find`/first-char check in last White move.
4. Database writes:
   - `0x00116400` — label `g_game_ptr` + pre comment — producer/readers of game pointer.
   - `0x00116408` — label `g_game_over` + pre comment — producers/writers/reader of game-over flag.
   - `0x00116409` — label `g_white_win` + pre comment — producer/writers/reader of White-win selector.
   - `0x001163e0` — label `g_error_string` + pre comment — startup ctor/setter/flush producer chain.
   - `0x0010e25e`, `0x0010f302`, `0x00104f58`, `0x00108b60`, `0x0010913c`, `0x00103b42`, `0x00108d28`, `0x0010e04a`, `0x0010c205`, `0x0010c3a1`, `0x00108398` — `post` comments naming each producer/value/command text.
5. Assumptions created or retired: none.
6. New threads: none.
