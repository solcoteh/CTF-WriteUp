# Thread 03-persistence-run-later: What does each call asking the system to run it later register?

## Thread report

1. Answer: Nothing is registered for later execution. There are no D-Bus/systemd/init-script/cron/task APIs or strings, and the two `system()` callers (`FUN_0010c205`, `FUN_0010c3a1`) only execute fixed `clear`/`echo -n <glyph>` commands synchronously for screen output.
2. Confidence: High — all `system` callers and the import/string lists were read.
3. Evidence:
   - `0x0010c205` — single `system("clear")`; constant `"clear"` at `0x111479`.
   - `0x0010c3a1` — 12 switch cases each call `fflush(stdout)` then `system("echo -n <piece glyph>")` with constants `0x1118ba` (`♟`), `0x1118c6` (`♞`), `0x1118d2` (`♝`), `0x1118de` (`♜`), `0x1118ea` (`♛`), `0x1118f6` (`♚`), `0x111902` (`♙`), `0x11190e` (`♘`), `0x11191a` (`♗`), `0x111926` (`♖`), `0x111932` (`♕`), `0x11193e` (`♔`).
   - `0x001105fc` — main invokes `FUN_0010c205` for clearing and `FUN_0010c3a1` indirectly through board rendering; no atexit/later-run registration other than global string destructor `_INIT_1` (`0x10cdad` -> `__cxa_atexit`).
   - strings/imports — no `org.freedesktop.systemd1`, unit writer, init script, cron, or scheduled-task strings; no `at`, `timer` or daemon imports.
4. Database writes:
   - `0x001105fc` — pre comment — "no persistence-run-later: read FUN_001105fc,FUN_0010c205,FUN_0010c3a1; checked 75 imports and all strings; ... system() only runs fixed clear and echo -n glyph commands synchronously".
   - `0x0010c205` — pre comment — same negative finding (system caller 1).
   - `0x0010c3a1` — pre comment — same negative finding (system caller 2).
5. Assumptions created or retired: none.
6. New threads: none.
