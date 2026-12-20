# Thread 18-bot-move: How does `FUN_0010f302` execute the bot's scripted move: which hidden table entries it reads, how it handles empty/own/enemy squares, what it prints, when it sleeps, and how it invokes the verdict?

## Thread report

1. Answer: `FUN_0010f302` is a scripted, blind bot: with `n = history.size()` (>=1 after White's append) it reads block1 source string `game+0xc0+(n-1)*0x20` (formula `(n+5)*0x20`) and block3 destination string `game+0xac0+(n-1)*0x20` (formula `(n+0x55)*0x20`), builds a move string from the actual piece on the source square plus source/destination coordinates, appends history (`FUN_00108d28`), and calls `FUN_0010dcd1(..., param6=1)` to apply the move blindly—no legality, empty-square, own-piece, or enemy checks; destination is overwritten and source becomes space. It prints only the cosmetic check warning (`(but who cares)`)—the `BOT IS THINKING HEAVILY!!!!!!!!!!!` print and `usleep(3000000)` are in main before the call—and calls verdict `FUN_00108398`, setting `DAT_00116408=1` if it returns 1 (and `DAT_00116409=1` when turn!=0).
2. Confidence: High — all 94 decompiled lines of `FUN_0010f302`, main's call/delay site, table constructor, and apply wrapper were read.
3. Evidence:
   - `0x0010f302` line 27 — `local_d0 = FUN_001098ee(game+0x40)` = history size; after White move this is 1 for first bot turn, so table index `n-1` = 0.
   - `0x0010f302` line 35 — `std::string(local_68, (local_d0+5)*0x20 + game)`: `(n+5)*0x20 = 0xc0+(n-1)*0x20`, block1 bot-from string (e.g. `pA3` first move).
   - `0x0010f302` line 37 — `std::string(local_48, (local_d0+0x55)*0x20 + game)`: `(n+0x55)*0x20 = 0xac0+(n-1)*0x20`, block3 bot-to string (e.g. `pA2` first move).
   - `0x0010f302` lines 39–59 — reads source/destination chars [1]=column (`toupper`), [2]=row; `FUN_0010586a(game,row-0x31,col-0x41)` gets actual piece at source; builds `piece_char + source_col_upper + source_row + "-" + dest_col_upper + dest_row` in `local_88`; subtracts `0x41`/`0x31` to zero-based coords.
   - `0x0010f302` line 60 — `FUN_00108d28(game, local_88)` appends bot move to history (on Black turn updates last pair's second string and repushes pair).
   - `0x0010f302` lines 61–62 — `FUN_0010dcd1(src_packed,dst_packed,&local_b4,local_a8,&local_d3,1)`: `local_b4=0` ep flags, `local_a8` zeroed 16-byte castling struct, `local_d3=0` promotion flags, `param6=1` bypass. In `FUN_0010dcd1`, `param6==1` skips all capture/throw/castling messages and directly calls `FUN_00104f58`, which copies source char to destination (overwriting any piece/empty), sets source to space, records capture in `game+0xa8`/`game+0x90` when destination occupied, clears ep/castling/promotion records, toggles turn with `FUN_00108b60`, sets +0x1000=1. Thus empty source writes a space, own piece is overwritten, enemy piece is overwritten/captured blindly.
   - `0x0010f302` lines 63–72 — `FUN_0010893a(game,0)` check test; if true and turn==0 prints `"White king is in check! (but who cares)\n"` (`0x111fc8`), else `"Black king is in check! (but who cares)\n"` (`0x111ff8`).
   - `0x0010f302` lines 73–83 — `FUN_00108398(game)`; if returns 1 and `FUN_00108bb6(game)==0` sets `DAT_00116408=1`, else sets `DAT_00116408=1` and `DAT_00116409=1`.
   - `0x001105fc` lines 86–89 — main prints `"BOT IS THINKING HEAVILY!!!!!!!!!!!"` (`0x112320`), `fflush(stdout)`, `usleep(3000000)` (3 seconds), then calls `FUN_0010f302`.
   - `0x00103b42` lines 19–58/105–144 — block1/block3 literals match table sequences; `0x00104f58` confirms board/state mutation details.
4. Database writes:
   - `0x0010f302` — bookmark `Note` category `Finding` — full bot behavior/table formulas/blind mutation/verdict.
   - `0x0010f302` — pre comment — scripted blind bot summary.
   - `FUN_0010f302` decomp lines 27, 35, 37, 39, 60, 61, 63, 73, 77, 80 — table reads, history, blind apply, check, verdict, flag writes.
   - `FUN_001105fc` decomp line 88 — `usleep(3000000)` = 3,000,000 microseconds (3 s) cosmetic bot delay.
5. Assumptions created or retired: none.
6. New threads: none.
