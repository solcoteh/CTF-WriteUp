# Thread 13-main-loop-and-menu: How does `FUN_001105fc` (main) initialize state, print board/history/status, parse N/M/Q, call player/bot paths, check win/lose flags and exit?

## Thread report

1. Answer: `FUN_001105fc` is the only top-level loop. It sets `local_81=1`, clears screen (`FUN_0010c205`) and prints the banner (`FUN_0010c21f`), then repeatedly: exits(0) printing White or Black win text if `DAT_00116408 != 0` (selected by `DAT_00116409 == 1`); flushes the pending error string (`FUN_0010c5a0`); prints `Commands: (N)ew game\t(M)ove \t(Q)uit \n` (`FUN_0010c57c`) and `Type here: `; reads one line and requires `length()==1`; a bit-mask jump table maps `Q/q` -> quit flag, `M/m` -> player path (`FUN_0010e25e`, board/status redraw, visible 3-second bot delay, `FUN_0010f302`), `N/n` -> new game (`FUN_0010e04a`, redraw), everything else -> `Option does not exist`; the loop continues while `FUN_00108b9c(DAT_00116400)==0` (= finished flag at game+0x1030), returning 0 after the quit flag or finished game.
2. Confidence: High — the whole 118-line decompiled main and every helper it calls were read.
3. Evidence:
   - `0x001105fc` decomp lines 20–26 — `local_81=1`; `FUN_0010c205()` (`system("clear")`); `FUN_0010c21f()` (banner); `std::string local_68=""`.
   - `0x001105fc` lines 27–45 — loop guard and win/lose block: `if (DAT_00116408 != 0) { if (DAT_00116409 == 1) print "\nCheckmate! White wins ... soviet ...!\n" (0x112268) else print "\nCheckmate! (Maybe...) But black surely wins the game!\n" (0x112230); fflush(stdout); exit(0); }`.
   - `0x001105fc` lines 47–54 — `FUN_0010c5a0()` prints/reset global error string `DAT_001163e0`; `FUN_0010c57c()` prints menu (`0x111a10`); `std::cout << "Type here: "` (`0x1122c0`); `std::getline(std::cin, local_68)`; if `length()!=1` print `"Invalid option. Type one letter only\n\n"` (`0x1122d0`) and repeat.
   - `0x001105fc` lines 56–108 — bit-mask dispatch on `*local_68`: `c-0x4d`, masks `0x1000000010`=Q/q, `0x100000001`=M/m, `0x200000002`=N/n.
   - `0x001105fc` lines 61–98 — M/m path: `DAT_00116400==0` -> `"No game running!\n"`; else `FUN_00108b9c(game)!=0` -> `"This game has already finished!\n"`; else `FUN_0010e25e(local_48)`, destructor, `FUN_0010c205`, `FUN_0010c21f`, `FUN_0010c853(game)` status, `FUN_0010ccce(game)` board, `"BOT IS THINKING HEAVILY!!!!!!!!!!!"` (`0x112320`), `fflush(stdout)`, `usleep(3000000)`, `FUN_0010f302()` bot, then clear/banner/status/board again.
   - `0x001105fc` lines 62–67 — N/n path: `FUN_0010e04a()` allocates/reconstructs game (`operator_new(0x1038)` + `FUN_00103b42` + old destroy); clear/banner/status/board.
   - `0x001105fc` lines 100–106 — Q/q sets `local_81=0`; unknown one-letter reaches `LAB_00110957` printing `"Option does not exist\n\n"`.
   - `0x001105fc` lines 109–117 — loop condition `FUN_00108b9c(DAT_00116400)==0`; cleanup local string; return 0.
   - `0x0010c205` — `system("clear")`; `0x0010c21f` — banner; `0x0010c57c` — menu; `0x0010c853` — status/history; `0x0010ccce`/`0x0010c5ef` — board; `0x00108b9c` — reads byte `game+0x1030` (finished flag).
   - post-main helpers `0x00110a8f`..`0x00110f6d` — string compare/append/operator+/chrono wrappers used by player/verdict/save path, no additional game loop.
4. Database writes:
   - `0x001105fc` — bookmark `Note` category `Finding` — full main-loop/menu/branch/global finding (updated to include thread 13 detail).
   - `0x00110a8f`, `0x00110acf`, `0x00110aee`, `0x00110b03`, `0x00110b64`, `0x00110b79`, `0x00110b98`, `0x00110bae`, `0x00110bcf`, `0x00110c1a`, `0x00110ca2`, `0x00110d8d`, `0x00110db9`, `0x00110edb`, `0x00110eed`, `0x00110f6d` — pre comments naming each post-main helper and its role.
5. Assumptions created or retired: none.
6. New threads: none.
