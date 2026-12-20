# Thread 02-persistence: How does it survive a reboot or logon?

## Thread report

1. Answer: It does not persist or autostart anything. The only file-writing code is the dead save routine `FUN_0010f6fb` (unreachable from the N/M/Q menu), and no cron/systemd/rc.local/shell-profile/preload/authorized_keys behavior exists; all `system` calls are fixed `clear`/`echo -n` UI commands.
2. Confidence: High — main and all system/file callers were read, plus the complete 75-import list and string set were checked.
3. Evidence:
   - `0x001105fc` — main loop only does menu, player move, bot, board print, exit; no file/persistence call.
   - `0x0010c205` — `system("clear")` using constant `"clear"` at `0x111479`; no file write.
   - `0x0010c3a1` — twelve fixed `echo -n <chess glyph>` system calls (`0x1118ba`..`0x11193e`); no file write.
   - `0x0010f6fb` — dead save routine (`ofstream` to `<name>.dat`); callerCount 0 (only self/unwind reference), unreachable from menu.
   - `0x0010fa2b` — dead load routine (`ifstream`); callerCount 0, unreachable.
   - import list (`list-imports`) — 75 imports only C++ streams/string/ifstream/ofstream, `system`, `usleep`, `ctime`, `time`/chrono, `memcpy/memmove/memset/memcmp`, `toupper/tolower/isupper`, allocator/exception/runtime; no cron/systemd/autostart API.
   - strings — no `/etc/cron`, `systemd`, `rc.local`, `.bashrc`, `ld.so.preload`, `authorized_keys`.
4. Database writes:
   - `0x001105fc` — bookmark `Note` category `Finding` — "no persistence: read FUN_001105fc,FUN_0010e04a,FUN_0010c205,FUN_0010c3a1,FUN_0010f6fb,FUN_0010fa2b; checked 75 imports, all strings; only file writer dead FUN_0010f6fb."
   - `0x001105fc` — pre comment — same negative persistence finding.
   - `0x00103890` — bookmark removed — `TODO` category `Assumption` consolidated TODO retired (scope/exhaustive-coverage assumption confirmed).
5. Assumptions created or retired:
   - retired: exhaustive line-level coverage of every own-code function/initializer/dead path/data table with library code grouped by purpose and single target `/ReallyBadChess` — confirmed by survey, plan, and imports/functions; bookmark removed at `0x00103890`.
6. New threads: none.
