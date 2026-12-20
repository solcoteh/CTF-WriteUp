# Thread 17-verdict-logic: How does `FUN_00108398` decide history count, expected piece/destination, substring comparison, win/lose return value, and how do callers set `DAT_00116408`/`DAT_00116409`?

## Thread report

1. Answer: `FUN_00108398` takes `n = history.size()` (after the current move was appended), reads hidden table entry `block2[n-1]` at `game + 0x5c0 + (n-1)*0x20`, builds expected piece `toupper(entry[0])` and expected destination `toupper(entry[1]) + (((entry[2]-0x2e)%8)+'1')` (e.g. `ke4` -> `K` + `E7`), copies the latest White move string from history, and prints debug `***{{{n|40|turn}}}***`. If `n > 39 && turn == 1` it returns 1 (White win after player's 40th move); if `turn == 1` it returns 0; otherwise (after bot move, turn 0) it requires `find(last_white_move, expected_destination) != npos` and first char == expected piece: success -> 0, any mismatch -> 1 (Black wins). Callers set `DAT_00116408=1` on verdict 1 (and additionally `DAT_00116409=1` when turn!=0), while main prints White win iff `DAT_00116409==1` else Black win then `exit(0)`.
2. Confidence: High — decompilation and assembly of `FUN_00108398` plus both callers and main flag branch were read.
3. Evidence:
   - `0x00108398` line 22 — `uVar4 = FUN_001098ee(param_1 + 0x40)` = history vector size.
   - `0x00108398` line 26 — `operator[](game + (uVar4 + 0x2d)*0x20)` with index0 (`esi=0` at `0x10843f`) -> `toupper` appended to `local_118`: expected piece uppercase (`ke4` -> `K`). Since called after history append (`n>=1`), offset is block2 `+0x5c0 + (n-1)*0x20`.
   - `0x00108398` lines 33–38 — assembly `0x1084cd` index1 (`esi=1`), `0x10851b` index2 (`esi=2`): `local_f8 = toupper(entry[1]) + char(((entry[2]-0x2e)%8)+'1')`; for `ke4`, entry[1]='e'->'E', entry[2]='4' (0x34): (0x34-0x2e)=6 -> '7' => `E7`.
   - `0x00108398` lines 39–42 — `FUN_0010991c(game+0x40, n-1)` returns latest history pair; `FUN_001093d2(local_b8, pair)` copies it; `local_d8` copies its first string (White move).
   - `0x00108398` lines 44–51 — prints `***{{{` + n + `|` + 0x28 (40) + `|` + turn + `}}}***\n` and `fflush(stdout)`.
   - `0x00108398` lines 52–58 — `if (n > 0x27 && turn==1) return 1`; `if (turn==1) return 0`.
   - `0x00108398` lines 60–76 — `std::string::find(local_d8, local_f8)`; if `npos` -> `bVar2=false`; else compare `local_d8[0]` to `local_118[0]`: equal -> true; returns 0 if true else 1.
   - `0x0010e25e` caller lines 337–347 — `FUN_00108398(game)==1`: if `FUN_00108bb6(game)==0` sets `DAT_00116408=1`; else sets `DAT_00116408=1` and `DAT_00116409=1`.
   - `0x0010f302` caller lines 73–83 — `FUN_00108398(game)==1`: if `FUN_00108bb6(game)==0` sets `DAT_00116408=1`; else sets both flags.
   - `0x001105fc` main lines 30–45 — if `DAT_00116408 != 0`: if `DAT_00116409 == 1` print `"Checkmate! White wins the game! (Now you only need to ... It was in every soviet ...!)\n"` (`0x112268`) else print `"Checkmate! (Maybe...) But black surely wins the game!\n"` (`0x112230`); `fflush(stdout); exit(0)`.
   - `0x0011065e` (Ghidra address) — instruction reading `DAT_00116408`; `0x0011066d` reads `DAT_00116409`.
4. Database writes:
   - `0x00108398` — bookmark `Note` category `Finding` — full verdict algorithm/formula/return condition.
   - `0x0011065e` — bookmark `Note` category `Finding` — main win/lose flag handling and all flag writer sites.
   - `0x0010f302` decomp line 73 — comment on bot verdict call/flag mapping.
   - `0x0010e25e` decomp line 337 — comment on player verdict call/flag mapping.
   - `FUN_00108398` decomp lines 22, 26, 33, 38, 39, 44, 52, 56, 60, 66, 76 — verdict step annotations.
5. Assumptions created or retired: none.
6. New threads: none.
