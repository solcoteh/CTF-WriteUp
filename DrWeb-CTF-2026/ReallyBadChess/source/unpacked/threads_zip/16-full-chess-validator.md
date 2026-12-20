# Thread 16-full-chess-validator: What does `FUN_0010cddc` plus `FUN_0010dcd1` and helpers validate when the scripted bypass is not taken: piece-specific movement, path clearance, check, castling, en passant, promotion, same-color capture?

## Thread report

1. Answer: When the scripted expected-move match fails, `FUN_0010e25e` calls `FUN_0010cddc` (`0x10cddc`), a conventional piece-by-piece chess legality checker: bishop diagonals, king one-square or two-square vertical castling with rights/path/attack checks, knight L-moves, pawn forward/double/capture/en-passant/promotion, queen lines, rook lines, using path-clearance `FUN_00107938`, occupancy `FUN_001078f6`, castling rights `FUN_0010582c`, castling attack-path `FUN_0010632e`, and self-check `FUN_00108970`. If valid it returns 1 and `FUN_0010dcd1` prints capture/en-passant/castling messages (unless bypass `param6==1`) and calls `FUN_00104f58` to mutate board/state; `FUN_0010dcd1` throws on same-color capture in non-bypass mode. Because the initial board/positions are non-standard, this validator is effectively unused on the winning path except when the player mistypes/tries ordinary chess moves.
2. Confidence: High — the entire 438-line validator, apply wrapper, and helpers were read.
3. Evidence:
   - `0x0010cddc` decomp line 34 — reads source piece via `FUN_0010586a(game,row,col)`, switches on `toupper(piece)`.
   - `0x0010cddc` lines 38–58 — `B`: `abs(dx)==abs(dy)` and `FUN_00107938(game,src,dst,2)` diagonal clearance; default prints `"!!!!Should not reach here. Invalid piece: "` + piece + `"\n\n\n"`.
   - `0x0010cddc` lines 59–168 — `K`: one-square any direction, or two-square vertical castling; checks current check with `FUN_0010893a(game,0)`, vertical clearance `FUN_00107938(...,0)`, right slot `3` king-side / `2` queen-side via `FUN_0010582c(game,slot,color)`, attack path via `FUN_0010632e`; writes castling record into `param_4`; errors `"Castling to the king side is not allowed.\n"` / `"Castling to the queen side is not allowed.\n"`.
   - `0x0010cddc` lines 169–201 — `N`: `(2,1)` or `(1,2)` offsets.
   - `0x0010cddc` lines 202–364 — `P`: same-column forward one step (White uppercase row+1, Black lowercase row-1) onto empty; double step from starting row 1 (White) / 6 (Black) with both intermediate/destination empty; diagonal capture direction; en-passant special case at source row 4→5 (White) / 3→2 (Black), retrieves last move via `FUN_00108ef2`+`FUN_00108c08`, verifies prior piece was pawn moving two squares vertically, sets `*param_3=1` plus captured-pawn coords, prints `"En passant move!\n"`; occupied diagonal capture prints `"Pawn captured a piece!\n"`; reaching row 7 (White) / row 0 (Black) sets `*param_5=1`, prints `"Pawn must be promoted!\n"`; invalid pawn move returns 0.
   - `0x0010cddc` lines 365–406 — `Q` and `R`: vertical/horizontal/diagonal checks with `FUN_00107938(...,0/1/2)` path clearance.
   - `0x0010cddc` lines 407–431 — post-move checks: `local_fc==false` -> `"Piece is not allowed to move to that square\n"`, return 0; `FUN_001078f6` occupancy + `FUN_0010397a` same-case color -> `"Position is already taken by a piece of the same color\n"`, return 0; `FUN_00108970(game,piece,src,dst,param_3)` simulated self-check -> `"Move would put player's king in check\n"`, return 0; else returns 1.
   - `0x0010dcd1` lines 23–70 — when `param6 != 1`: reads source/destination, if destination empty and `*param_3` prints/sets `"Pawn captured by \"en passant\" move!\n"`; if destination occupied same color prints `"Error. We should not be making this move\n"` and `__cxa_throw`; else builds `FUN_001039f0(piece)` + `" captured!\n"` via `FUN_00110bcf`; if `*param_4` prints/sets `"Castling applied!\n"`.
   - `0x0010dcd1` line 72 — always calls `FUN_00104f58(DAT_00116400,src,dst,param3,param4,param5)` to apply capture/en-passant/castling/promotion/board/turn update.
   - helper addresses — `0x00107938` path-clearance + throws path error strings; `0x001071b2` row/column first-piece Q/R scanner; `0x0010632e` attack/move generation scanner; `0x001078f6` occupancy check; `0x0010582c` castling rights lookup; `0x0010893a`/`0x00108970` check tests; `0x00108ef2`/`0x00108c08` previous-move parse; `0x00104f58` state mutation.
4. Database writes:
   - `0x0010cddc` — bookmark `Note` category `Finding` — full validator rules/helpers/errors finding.
   - `0x0010dcd1` — bookmark `Note` category `Finding` — apply-wrapper/bypass/throw/state-mutation finding.
   - `0x0010cddc`, `0x0010dcd1` — pre comments — role and helper/error summary.
   - `FUN_0010cddc` decompilation comments at lines 34, 50, 111, 140, 175, 203, 266, 360, 367, 396, 407, 411, 423, 425 — per-piece/branch annotations.
   - `FUN_0010dcd1` decompilation comments at lines 23, 29, 43, 62, 72 — bypass/error/apply annotations.
5. Assumptions created or retired: none.
6. New threads: none.
