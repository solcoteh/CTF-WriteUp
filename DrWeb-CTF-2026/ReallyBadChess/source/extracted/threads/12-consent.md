# Thread 12-consent: Can the user see, agree to and stop every action the program takes?

## Thread report

1. Answer: Every reachable action is user-visible and stoppable: the only loop is main's console menu (`M/m` move, `N/n` new game, `Q/q` quit; exit(0) only at win/lose), input is echoed/validated with explicit messages, and the bot reply after each player move is visibly announced (`BOT IS THINKING HEAVILY!!!!!!!!!!!` + 3-second delay) and printed on the board. Save/load/undo exist only as dead code and are never offered or triggered; no hidden action runs silently (error text is merely printed at the next loop top).
2. Confidence: High — main, every UI printer, and all reachable state-changing paths were read.
3. Evidence:
   - `0x001105fc` — main loop: `FUN_0010c205` (clear), `FUN_0010c21f` (banner), top-of-loop win/lose flag check (`DAT_00116408`, `DAT_00116409`, `fflush`, `exit(0)`), `FUN_0010c5a0` (print pending error), `FUN_0010c57c` (menu text), `"Type here: "` + `getline`, length==1 else `"Invalid option. Type one letter only\n\n"`, jump mask for `M/m`,`N/n`,`Q/q`, else `"Option does not exist\n\n"`.
   - `0x001105fc` decomp lines 56–108 — jump table: `Q/q` sets `local_81=0` (loop end, returns 0); `N/n` calls `FUN_0010e04a` and reprints; `M/m` checks game exists/finished, calls `FUN_0010e25e`, reprints, prints `"BOT IS THINKING HEAVILY!!!!!!!!!!!"` (`0x112320`), `fflush(stdout)`, `usleep(3000000)`, calls `FUN_0010f302`, reprints.
   - `0x0010c57c` — prints `"Commands: (N)ew game\t(M)ove \t(Q)uit \n"`.
   - `0x0010c5a0` — prints global pending error string `DAT_001163e0` with `endl`, then resets it.
   - `0x0010c853` — status/history/captured/turn display (paths `0x112...`).
   - `0x0010ccce` / `0x0010c5ef` — board headers and rows; `0x0010c3a1` renders each piece glyph.
   - `0x001105fc` — no save/load/undo command in dispatcher; `0x0010e0d1`, `0x0010f6fb`, `0x0010fa2b` have zero real callers.
4. Database writes:
   - `0x001105fc` — bookmark `Note` category `Finding` — full menu-loop/consent finding.
   - `0x001105fc` — pre comment — menu text, prompt, M/N/Q dispatch, bot automatic visible reply, errors, Q exit.
   - `0x0010c57c` — pre comment — menu string.
   - `0x0010c853` — pre comment — last moves/captured/turn printer.
   - `0x0010ccce` — pre comment — board header/row printer.
   - `0x0010c5a0` — pre comment — pending error flush/reset.
5. Assumptions created or retired: none.
6. New threads: none.
