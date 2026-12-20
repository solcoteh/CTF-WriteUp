# Thread 06-capability-execution: What does the code do with execution of external commands/processes?

## Thread report

1. Answer: Execution is limited to two fixed UI `system()` callers: `FUN_0010c205` (`screen_clear_system_clear`, runs constant `"clear"` at `0x111479`) and `FUN_0010c3a1` (`print_piece_glyph_echo`, runs twelve constant `echo -n <glyph>` strings at `0x1118ba`..`0x11193e`). No `exec*`, `fork`, `posix_spawn`, or `popen` import exists, and no user input reaches a command string.
2. Confidence: High — both callers and all 75 imports/strings were read.
3. Evidence:
   - `0x0010c205` — `system("clear")` with constant pointer `0x111479`.
   - `0x0010c3a1` — switch on piece byte (`B/K/N/P/Q/R/b/k/n/p/q/r`), `fflush(stdout)`, then `system(&DAT_...)` for constants `0x1118ba` `♟`, `0x1118c6` `♞`, `0x1118d2` `♝`, `0x1118de` `♜`, `0x1118ea` `♛`, `0x1118f6` `♚`, `0x111902` `♙`, `0x11190e` `♘`, `0x11191a` `♗`, `0x111926` `♖`, `0x111932` `♕`, `0x11193e` `♔`.
   - imports — no `execve/execvp/fork/vfork/posix_spawn/popen/system` beyond the single `system` import; `system` is imported once and referenced only by those two functions.
   - `0x001105fc` — main calls `FUN_0010c205` directly and `FUN_0010c3a1` via `FUN_0010c5ef` piece rendering; no command built from menu/move input.
4. Database writes:
   - `0x0010c205` — label `screen_clear_system_clear` — names first `system` caller.
   - `0x0010c205` — pre comment — fixed `system("clear")` at `0x111479`; producer static literal, sink `system`.
   - `0x0010c3a1` — label `print_piece_glyph_echo` — names second `system` caller.
   - `0x0010c3a1` — pre comment — lists all 12 fixed `echo -n` glyph commands and producer/sink.
   - `0x001105fc` — pre comment — "no execution beyond fixed UI commands ... checked imports for exec*/fork/posix_spawn/popen — absent."
5. Assumptions created or retired: none.
6. New threads: none.
