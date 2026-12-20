# Thread 09-capability-persistence: What does the code do with file persistence/game save files, or is it absent?

## Thread report

1. Answer: There is only a local plaintext game save/load pair: `FUN_0010f6fb` (`save_game_dead`, writes `<name>.dat` with a timestamp header and move history) and `FUN_0010fa2b` (`load_game_dead`, reads/validates/rebuilds `<name>.dat`). Both have zero real callers and are completely unreachable from main's single-letter N/M/Q menu, so no reachable file persistence exists; no other file read/write exists.
2. Confidence: High — both functions' bodies, imports, prompts/strings, and main's menu dispatch were read.
3. Evidence:
   - `0x0010f6fb` — `std::getline` filename -> append `.dat`; `std::ofstream` open; `ctime`/`system_clock::now` header `"[Chess console] Saved at: "` (`0x112059`); prompts `0x112028`/`0x112078`; error `0x111ff3?` "Error creating file! Save failed\n".
   - `0x0010fa2b` — `std::ifstream` open; error `"Error loading "` (`0x1121d1`) + `". Creating a new game instead"`; validation strings `0x1120e8`, `0x112130`, `0x112178`; reconstructs game with `FUN_00103b42` and replays via `FUN_0010cddc`/`FUN_0010dcd1`/`FUN_00108d28`; success `0x1121bf`.
   - `0x001105fc` — main menu accepts only `M/m`, `N/n`, `Q/q`; no save/load command exists.
   - imports — single `ofstream`/`ifstream` pair; no `rename`, `unlink`, `chmod`, fopen variants, or other file writes.
4. Database writes:
   - `0x0010f6fb` — label `save_game_dead` — names dead save function.
   - `0x0010f6fb` — pre comment — save prompt, `.dat` append, ofstream, timestamp header, error/success strings, unreachable.
   - `0x0010fa2b` — label `load_game_dead` — names dead load function.
   - `0x0010fa2b` — pre comment — load prompt, `.dat`, ifstream, error/new-game path, validation error strings, replay call chain, unreachable.
   - `0x001105fc` — pre comment — negative: no persistent file write outside dead save/load; both unreachable from N/M/Q menu.
5. Assumptions created or retired: none.
6. New threads: none.
