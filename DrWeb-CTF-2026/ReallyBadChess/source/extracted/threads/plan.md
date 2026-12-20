# Plan: ReallyBadChess

Brief: C:\Users\solcoteh\Documents\Default Project\reva-analysis\ReallyBadChess\brief.md

## Playbooks consulted

- verdict — used, adapted from malware classification to a game-purpose/benign-vs-suspicious verdict plus full present/absent capability accounting and the final Persian report.
- persistence-and-capabilities — used for persistence, later-execution and privilege negative/positive checks and capability-group accounting.
- network-and-c2, config-extraction, decoding-and-decryption, detection-and-signatures, types-and-database-cleanup, unpacking-and-loaders, chains-and-mixed-artifacts — not consulted because the survey shows a single native C++ game with no network, config blob, crypto, detection request, type-cleanup request, packing, or multi-stage chain.

## Threads

### 01-identity
- Question: What does the program say it is: name, version, build?
- Start: `get-strings` regex `\\.pdb|VS_VERSION_INFO|ProductVersion|Go build ID|/rustc/`; ELF export names, section names, `.comment` GCC string, ASCII banner and title strings at 0x001115e8 and surrounding banner lines.
- Closes when: every identity source is read and any name/version/build strings with addresses are recorded — refuted if all sources checked and none identifies a product beyond the banner/build metadata.
- Must exist: a `Note` bookmark category `Identity` at each identity string (banner/title addresses such as 0x001115e8, `.comment` if readable).
- Playbook: none

### 02-persistence
- Question: How does it survive a reboot or logon?
- Start: persistence-related imports and strings: `ifstream`/`ofstream`, save/load prompts 0x00112028-0x00112212, `system` import, Linux ELF persistence locations (cron, systemd, rc.local, bashrc, ld.so.preload, authorized_keys).
- Closes when: every file-writing/save/load candidate and every persistence-related candidate is read or shown unreachable — refuted if any code installs an autostart/cron/service/hook.
- Must exist: a `Note` bookmark category `Finding` at 0x001105fc with the negative line `no persistence: read <functions>; checked <imports, strings>` (or a Finding bookmark at the install code if found).
- Playbook: persistence-and-capabilities

### 03-persistence-run-later
- Question: What does each call asking the system to run it later register?
- Start: Linux ELF later-execution candidates: D-Bus `org.freedesktop.systemd1`, systemd unit writers, init-script writers, cron/scheduled-task strings; imports `system` at 0x001035f0 and any command strings.
- Closes when: every candidate is read, or the absence of later-execution APIs/strings is confirmed — refuted if any function registers a service/task/command with the system.
- Must exist: a comment at 0x001105fc (and at the `system` caller once located) with `no persistence-run-later: read <functions>; checked <imports, strings>`.
- Playbook: persistence-and-capabilities

### 04-privilege
- Question: Does it raise its privilege?
- Start: `setuid`, `setgid`, `sudo`, `pkexec`, `runas`, Linux capability strings/imports; ELF dynamic imports (none expected).
- Closes when: every privilege-related import/string is checked and the callers of `system` are read — refuted if any setuid/sudo/pkexec/capability-raising path exists.
- Must exist: a comment at 0x001105fc with `no privilege: read <functions>; checked <imports, strings>`.
- Playbook: persistence-and-capabilities

### 05-capability-network
- Question: What does the code do with network access, or is it absent?
- Start: network imports and strings (socket/connect/curl/wget/http/https/URL/IP) against the import list and 224 strings; survey lists none.
- Closes when: every possible network import/string and all own-code callers of external imports are checked — refuted if any network API or URL/domain/IP string exists or is called.
- Must exist: a comment at 0x001105fc with `no network: read <functions>; checked <imports, strings>`.
- Playbook: persistence-and-capabilities

### 06-capability-execution
- Question: What does the code do with execution of external commands/processes?
- Start: `system` import at 0x001035f0 and string references; check all callers of `system` and any `exec*`/`fork`/`posix_spawn` absence.
- Closes when: every caller of `system` is read and its command string traced to a producer (likely screen clear) — refuted if any arbitrary/attacker-controlled command is executed.
- Must exist: a function name and comment at each `system` caller (`FUN_...` with command text), or `no execution beyond <specific> ...` comment at 0x001105fc.
- Playbook: persistence-and-capabilities

### 07-capability-memory
- Question: What does the code do with memory manipulation/allocation, or is it absent?
- Start: memory imports (`mmap`, `VirtualAlloc`, `mprotect`, `memcpy`, `memmove`, `memset`, `operator new/delete`) and potential exec-memory strings; check callers of raw mem* imports.
- Closes when: every memory-related import caller is read, distinguishing normal C++ string/vector allocation/ownership from executable-memory/injection behavior — refuted if any function maps executable memory, injects code or performs unusual process-memory access.
- Must exist: a comment at 0x001105fc with `no high-risk memory capability: read <functions>; checked <imports, strings>` and comments at callers if any.
- Playbook: persistence-and-capabilities

### 08-capability-crypto
- Question: What does the code do with cryptography, or is it absent?
- Start: crypto imports/strings (EVP_*, Crypt*, AES, RSA, Base64 alphabets, key-like hex); survey lists none.
- Closes when: import list and all 224 strings are checked and all functions using interesting constants are read — refuted if any cryptographic routine/key/encoding exists.
- Must exist: a comment at 0x001105fc with `no crypto: read <functions>; checked <imports, strings>`.
- Playbook: persistence-and-capabilities

### 09-capability-persistence
- Question: What does the code do with file persistence/game save files, or is it absent?
- Start: `ifstream`/`ofstream` imports, save/load prompts 0x00112028-0x00112212, `ctime` import, file-extension strings; check callers.
- Closes when: every `ifstream`/`ofstream` caller is read and the save/load format/behavior is described, including reachability — refuted if any persistent file write outside game save/load exists or if save/load is reachable unexpectedly.
- Must exist: a function name and comment at each file I/O function (e.g. save/load function addresses), or negative line.
- Playbook: persistence-and-capabilities

### 10-capability-anti-analysis
- Question: Does the code detect debuggers, VMs, sandboxes or tamper with analysis, or is it absent?
- Start: anti-analysis imports/strings (`ptrace`, `IsDebuggerPresent`, `sysctl`, timing checks, `/proc`, env vars); survey shows no ptrace/network/anti-analysis imports.
- Closes when: all 75 imports, 224 strings and suspicious functions/constants (ctime/time, usleep, environment reads) are checked — refuted if any anti-debug/anti-VM/evasion logic exists.
- Must exist: a comment at 0x001105fc with `no anti-analysis: read <functions>; checked <imports, strings>`.
- Playbook: persistence-and-capabilities

### 11-payload-fate
- Question: What happens to each file or buffer it reads, writes, drops or decodes (and to anything passed to `system`)?
- Start: `system` caller, `ifstream`/`ofstream` save/load functions, and any buffer decode paths; ELF Linux start points.
- Closes when: each read/write/system call is traced from producer to sink and the saved/loaded data format and command text are explained — refuted if any downloaded/dropped/decoded payload is executed or hidden.
- Must exist: a comment at 0x001105fc and at each file/system caller naming both producer and sink; a Finding bookmark at save/load implementation.
- Playbook: verdict

### 12-consent
- Question: Can the user see, agree to and stop every action the program takes?
- Start: UI/menu strings (`Commands: (N)ew game (M)ove (Q)uit`, `Type here:`, quit handling) and save/load prompts; check whether save/load/undo is reachable from the user menu.
- Closes when: every user-facing path and hidden/unreachable action is read and the consent/visibility answer is documented — refuted if any hidden action runs without a user-visible command.
- Must exist: a comment at each UI/menu call with its text and a Finding bookmark at the menu loop 0x001105fc.
- Playbook: verdict

### 13-main-loop-and-menu
- Question: How does `FUN_001105fc` (main) initialize state, print board/history/status, parse N/M/Q, call player/bot paths, check win/lose flags and exit?
- Start: 0x001105fc; callees/helpers after main at 0x00110a8f-0x00110f6d and banner/printer routines.
- Closes when: the full body (all 112 decompiled lines) and every helper it calls are read, with each branch and global (`DAT_00116408`, `DAT_00116409`, `game+0x102c`, loop flag) mapped — refuted if another top-level loop or menu path exists.
- Must exist: a `Note` bookmark category `Finding` at 0x001105fc; comments/renames for each post-main helper at 0x00110a8f-0x00110f6d.
- Playbook: none

### 14-game-init-and-hidden-tables
- Question: How is the `game` object laid out and initialized: where are the 120 scripted `std::string` entries (three 40-entry tables), the 8x8 board, turn/state fields, history vector, captured lists and initial piece placement?
- Start: initialization calls from main (`FUN_0010c205`, `FUN_0010c21f`) and constructors/initializers in 0x0010397a-0x0010cddc; game offsets `+0xc0` (bot-from), `+0x5c0` (expected White), `+0xac0` (bot-to), `+0xfc0` (board), `+0x102c` (turn), `+0x40` (history vector).
- Closes when: every initializer writes/read and the exact initial board/string tables are extracted and verified against the binary data — refuted if any table has different count/location/initial board.
- Must exist: a `Note` bookmark category `Finding` at each initializer function; database comments/labels for game offsets 0x001105fc context and the table base addresses in static data/bss if applicable.
- Playbook: none

### 15-player-move-bypass
- Question: Exactly how does `FUN_0010e25e` parse source/destination, compare against the hidden expected string, bypass full legality when the destination column is lowercase, decode the row through `67812345`, apply capture/teleport/promotion/castling/en-passant, update history/turn and call the verdict?
- Start: 0x0010e25e; strings around input errors 0x00111de8-0x00111f66; helper functions it calls.
- Closes when: the full body (all 329 decompiled lines) and all helpers called are read, every local (`local_1a6`, `local_1a5`, etc.), both branches (bypass vs `FUN_0010cddc`) and the recorded move-string format are explained — refuted if the bypass condition or row mapping differs.
- Must exist: a `Note` bookmark category `Finding` at 0x0010e25e; comments at the bypass compare and at each helper call; a Finding bookmark at the lowercase-destination check and row-decode site.
- Playbook: none

### 16-full-chess-validator
- Question: What does `FUN_0010cddc` plus `FUN_0010dcd1` and helpers validate when the scripted bypass is not taken: piece-specific movement, path clearance, check, castling, en passant, promotion, same-color capture?
- Start: 0x0010cddc, 0x0010dcd1, and the error strings 0x001111e0-0x0011140f / 0x00111c38-0x00111ca0.
- Closes when: the full validator and its move helpers are read and each error branch/legality rule is mapped — refuted if validation differs from standard chess or contains hidden scripted logic.
- Must exist: a `Note` bookmark category `Finding` at 0x0010cddc; comments at each rule/error branch; a Finding bookmark at 0x0010dcd1.
- Playbook: none

### 17-verdict-logic
- Question: How does `FUN_00108398` decide history count, expected piece/destination, substring comparison, win/lose return value, and how do callers set `DAT_00116408`/`DAT_00116409`?
- Start: 0x00108398; callers at 0x0010ef45 (player path) and 0x0010f61e (bot path); strings for win/lose messages 0x00112230 and 0x00112268.
- Closes when: all 83 decompiled lines are read and each branch/`find`/`toupper`/row-decode expression is explained with exact offsets and callers — refuted if the verdict condition or flag mapping differs.
- Must exist: a `Note` bookmark category `Finding` at 0x00108398; comments at each caller; a Finding bookmark at main's flag handling near 0x001105fc.
- Playbook: none

### 18-bot-move
- Question: How does `FUN_0010f302` execute the bot's scripted move: which hidden table entries it reads, how it handles empty/own/enemy squares, what it prints, when it sleeps, and how it invokes the verdict?
- Start: 0x0010f302; strings `BOT IS THINKING HEAVILY!!!!!!!!!!!` 0x00112320 and check warnings 0x00111fc8/0x00111ff8; `usleep` call at 0x00110902? (verify in function).
- Closes when: all decompiled lines are read; table index formulas, blind board mutation, `usleep` argument, check-message logic and verdict call are documented — refuted if bot validates legality or uses any other move source.
- Must exist: a `Note` bookmark category `Finding` at 0x0010f302; comments at table reads, usleep call and verdict call.
- Playbook: none

### 19-dead-save-load-undo
- Question: Which functions implement save/load/undo (and any other unreachable code), are they reachable from `main`'s menu, and could they alter history/win state?
- Start: uncalled functions (callerCount 0): 0x0010596e, 0x00107d82, 0x0010e0d1, 0x0010f6fb, 0x0010fa2b; `ifstream`/`ofstream` import callers; strings 0x00111db0-0x00111f01 and 0x00112028-0x00112212.
- Closes when: every uncalled function and every file-I/O caller is read and classified, and reachability from main/exports/init arrays is proven — refuted if a hidden menu command or indirect call reaches them.
- Must exist: a `Note` bookmark category `Finding` at each dead function; comments at each file-I/O caller; a Finding bookmark at the menu parser confirming only N/M/Q.
- Playbook: none

### 20-early-own-code-cluster
- Question: What does every own-code function in 0x0010397a-0x0010586a do (including large functions 0x00103b42, 0x00104f58, 0x001053c2 and the constructors/IO/UI helpers), which are reached from main, and which are library-like/diagnostic?
- Start: 0x0010397a; list through 0x0010586a from the survey.
- Closes when: every function in the range is decompiled/read, its role and callers/callees recorded, and each is linked to a main-reachable or dead path — refuted if any function in the range remains unclassified.
- Must exist: a function comment/bookmark naming each function in the range (or a grouping Finding bookmark listing addresses by role).
- Playbook: none

### 21-mid-own-code-cluster
- Question: What does every own-code function in 0x0010586a-0x00108a92 do (board getters/setters, game helpers, large functions 0x0010596e, 0x0010632e, 0x001071b2, 0x00107938, 0x00107d82, 0x0010882a and 0x00108a92), and how do they support board state, captures, comparisons and verdict?
- Start: 0x0010586a through 0x00108a92.
- Closes when: every function is decompiled/read and its role/callers recorded — refuted if any remains unclassified.
- Must exist: a function comment/bookmark naming each function in the range.
- Playbook: none

### 22-state-and-piece-helpers-cluster
- Question: What does every own-code function in 0x00108b60-0x0010cddc do (turn toggle, move application, check detection, piece lookups, small state helpers, large functions 0x0010913c, 0x00109b16, 0x0010a1ae, 0x0010ac52, 0x0010b3ec, 0x0010b57e, 0x0010b7a2, 0x0010c5ef, 0x0010c853, etc.)?
- Start: 0x00108b60 through 0x0010cddc.
- Closes when: every function is decompiled/read and classified with callers/callees — refuted if any remains unclassified.
- Must exist: a function comment/bookmark naming each function in the range.
- Playbook: none

### 23-late-validation-and-result-cluster
- Question: What do 0x0010cdbc, 0x0010dcd1, 0x0010e04a, 0x0010e0d1 and 0x0010e25e's remaining helpers do (excluding the main validator/player move already covered), and how do they apply moves, handle promotions/castling, and update history/captures?
- Start: 0x0010cdbc, 0x0010dcd1, 0x0010e04a, 0x0010e0d1 and helper calls from 0x0010e25e not covered elsewhere.
- Closes when: every function in this cluster is read and tied to move application/state mutation — refuted if any function remains unclassified.
- Must exist: a function comment/bookmark naming each function in this cluster.
- Playbook: none

### 24-post-bot-and-pre-main-cluster
- Question: What do 0x0010f6fb, 0x0010fa2b, 0x001105fc (main, already covered) and functions before main do — are 0x0010f6fb/0x0010fa2b dead save/load/setup code or reachable bot helpers?
- Start: 0x0010f6fb, 0x0010fa2b; caller references from main/constructors.
- Closes when: both functions' bodies and callers are read and classified; any overlap with save/load is linked to thread 19 — refuted if either is reachable from main through an indirect path not yet seen.
- Must exist: a `Note` bookmark category `Finding` at 0x0010f6fb and 0x0010fa2b.
- Playbook: none

### 25-post-main-helpers
- Question: What does every own-code function after main (0x00110a8f-0x00110f6d) do, and how does main use them for output, coordinate conversion, board printing and win/loss text?
- Start: 0x00110a8f through 0x00110f6d.
- Closes when: each function is read and its role/callers recorded — refuted if any remains unclassified.
- Must exist: a function comment/bookmark naming each function in the range.
- Playbook: none

### 26-own-code-coverage-audit
- Question: Is every one of the program's own-code functions and every hidden data/global value accounted for, with no small part left unexamined?
- Start: complete function list 0x0010397a-0x001110f6d and data ranges 0x00111000-0x0011236c / 0x00116000-0x0011640f; compare with survey 359 functions (excluding PLT thunks and runtime stubs).
- Closes when: a coverage table maps every own function to a thread, annotation or explicit library/runtime classification, and every own data table/global is listed with address and role — refuted if any function/data item has no entry.
- Must exist: a `Note` bookmark category `Coverage` at 0x00103890 (or main) listing counts/ranges and exceptions; comments/bookmarks at every previously unannotated function.
- Playbook: none

### 27-winnability-and-winning-line
- Question: Is the game winnable, under exactly which conditions, and what is the complete 40-move canonical winning input line (plus legitimate alternatives/edge cases) derived from the hidden tables?
- Start: decoded `block2` expectations from 0x001105fc/game+0x5c0, verdict logic 0x00108398, bypass 0x0010e25e, bot table 0x0010f302.
- Closes when: all 40 expected moves are decoded (piece, destination column, decoded row), source sequence is traced on the simulated board under bot responses, the winning/losing messages and move-40 behavior are verified, and alternatives/traps (uppercase col, row 0, substring bug, promotion) are explained — refuted if any block2 decode/order/condition differs.
- Must exist: a `Note` bookmark category `Finding` at 0x00108398/0x0010e25e/0x0010f302 listing the 40-move line or table reference; a Finding bookmark at the block2 table initialization.
- Playbook: none

### 28-entry-points
- Question: Is every entry point and export body read?
- Start: entry 0x00103890, `_INIT_0` 0x00103970, `_INIT_1` 0x0010cdad, `_FINI_0` 0x00103930, `_DT_INIT` 0x00103000, `_DT_FINI` 0x00110fe8, exports `entry`, and data exports `cin/cout/cerr/stdout/typeinfo` 0x00115b70/0x00116040/0x00116080/0x001161a0/0x001162c0.
- Closes when: each function body is read or marked as standard startup/shutdown, and each data export is classified — refuted if an export has unread non-standard behavior.
- Must exist: a comment at each entry/export address (role, or `unread — <reason>`), and a `Note` bookmark category `Finding` at 0x00103890 for the entry.
- Playbook: none

### 29-producers
- Question: Is every reported value traced to its producer (win/lose flags, turn, history count, board cells, table entries, captured lists, command text for `system`, initial board)?
- Start: globals `DAT_00116408`/`DAT_00116409` at 0x00116408/0x00116409, game fields `+0x40`, `+0xfc0`, `+0x102c`, `+0x1030`, `DAT_00116400`, and every value another thread reports.
- Closes when: each producer function/slot is read and named, with its writers/readers identified — refuted if any reported value has no traced origin.
- Must exist: a function name and comment at each producer (at minimum at writers of DAT_00116408/9, turn field, history vector, board init and table init).
- Playbook: none

### 30-verdict
- Question: Which final verdict does the evidence support: benign game, potentially unwanted, malicious, or undetermined; and is it winnable?
- Start: entry point 0x00103890 and main 0x001105fc.
- Closes when: `candidates: malicious, potentially unwanted, benign, undetermined — separated by:` hidden execution of an unverified payload, or persistence/theft without consent (malicious); visible offers, consent and uninstall (potentially unwanted); behaviour matching the product identity (benign); an open thread that decides it (undetermined). Also state the game verdict (ordinary chess cannot win; scripted 40-move line wins).
- Must exist: a `Note` bookmark category `Verdict` at 0x00103890 listing each behaviour's address and the final verdict; final report delivered in colloquial Persian.
- Playbook: persistence-and-capabilities (adapted)

## Done-when map

- Verdict and every present capability with address evidence (menu, move, bot, verdict, board/init, save/load/undo, UI strings) plus every absent survey capability group (network, execution, memory, crypto, persistence, anti-analysis) with where looked: threads 01-13, 15-19, 24-25, 28-30.
- Every own-code function in 0x10397a-0x110f6d (including helpers, initializers and dead save/load/undo paths) and every hidden data table/global (game+0xc0..+0xfc0, globals 0x116000-0x11640f) accounted for with at least one database annotation/bookmark or explicit report coverage line: threads 13-26, 28-29.
- Winnability verdict and exact winning condition/40-move sequence explained from the code (FUN_00108398, FUN_0010e25e, FUN_0010f302 and the scripted tables): threads 14-18, 27.
- Final report delivered in colloquial Persian covering all findings, with no reading section omitted and understandable to a non-expert Persian reader: thread 30 and the final report deliverable, supported by all threads 01-29.
