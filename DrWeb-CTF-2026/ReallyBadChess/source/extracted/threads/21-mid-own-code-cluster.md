# Thread 21-mid-own-code-cluster: What does every own-code function in 0x0010586a-0x00108a92 do (board getters/setters, game helpers, large functions 0x0010596e, 0x0010632e, 0x001071b2, 0x00107938, 0x00107d82, 0x0010882a and 0x00108a92), and how do they support board state, captures, comparisons and verdict?

## Thread report

1. Answer: The 15 functions in `0x10586a`–`0x108a92` provide board access (`0x10586a` direct, `0x1058a0` packed coords, `0x1058d4` with hypothetical move overlay), attack/check scanning (`0x10632e` full attack detector, `0x10882a`/`0x10893a`/`0x108970` check wrappers, `0x1089e8` king finder, `0x108a92` attack-record append), occupancy/path checks (`0x1078f6`, `0x107938`), verdict calculation (`0x108398`), and two dead helpers (`0x10596e` dead attack scanner, `0x107d82` dead castling-path scanner with helper `0x1071b2`). They support validator legality/castling/self-check and the scripted win/lose verdict; `0x10596e`, `0x107d82`, and `0x1071b2` have no reachable callers.
2. Confidence: High — all bodies in the range were decompiled/read, including the two functions missing from the earlier local dump (`0x10596e`, `0x107d82`) fetched via Reva.
3. Evidence:
   - `0x0010586a` — board getter `game+0xfc0+row*8+col` (boundary from thread 20).
   - `0x001058a0` — packed-coordinate board getter: row=low 32 bits, col=high 32 bits; `*(game+0xfc0+row*8+col)`.
   - `0x001058d4` — hypothetical board getter: overlay null -> board getter; if square equals overlay source (+4/+8) returns `' '`; if equals dest (+0xc/+0x10) returns `*overlay`; else board getter. Used by check/castling scanner to simulate a move.
   - `0x0010596e` — dead 2495-byte attack scanner: 8 line directions plus knight/pawn checks for opponent Q/R/B/K/P; no call refs (unwind metadata only), unreachable.
   - `0x0010632e` — 3716-byte attack scanner on a target square: clears 0x98-byte result struct, scans four orthogonal/diagonal rays and diagonals for first non-empty piece (`0x1058d4` overlay), records enemy Q/R and adjacent K; scans pawn capture diagonals and knight offsets; appends 16-byte records via `0x108a92` (flag byte 1, count, row,col,dir,piece). Used by `0x10882a`/castling path validation.
   - `0x001071b2` — 1859-byte line scanner: walks row/column from square in direction to first non-space piece; returns true when piece color differs and toupper is Q/R; used only by dead `0x107d82`.
   - `0x001078f6` — occupancy test: returns true if board square != space; used by validator and `0x10dcd1`.
   - `0x00107938` — 1097-byte path-clearance checker: validates direction type 0 vertical/1 horizontal/2 diagonal by scanning intermediate squares; returns 1 clear, 0 blocked, prints `"Vertical/Horizontal/Diagonal path ... is not clear!\n"` and throws `__cxa_throw` on invalid direction (strings include `Error. Diagonal move not allowed`, `Error. Movement is horizontal but column is the same`, `Error. Movement is vertical but row is the same`).
   - `0x00108398` — verdict function (see thread 17): history count/expected block2 compare/win-lose.
   - `0x0010882a` — check wrapper: if `param_3` null or its piece char toupper != `'K'`, finds king for `param_2` color via `0x1089e8`; else uses packed coords at `param_3+0xc`; calls `0x10632e`, returns `result[0]==1`.
   - `0x0010893a` — current-player check wrapper: `turn=FUN_00108bb6(game)`, returns `FUN_0010882a(game,turn,param_2)`.
   - `0x00108970` — self-check wrapper: builds 21-byte descriptor (piece, source row/col, dest row/col) and calls `FUN_0010893a(game,descriptor)`, returns bool (validator error `Move would put player's king in check`).
   - `0x001089e8` — king finder: scans board for `'K'` if color==0 else `'k'`, returns packed coords (col high32,row low32), 0 if absent.
   - `0x00108a92` — attack-record append: sets result flag=1, increments count at +4, writes 16-byte record (row,col,dir,toupper(piece)) at record index.
4. Database writes:
   - `0x0010586a` — bookmark `Note` category `Finding` — grouping coverage list for all 15 functions in thread 21.
   - `0x001058a0`, `0x001058d4`, `0x0010632e`, `0x001071b2`, `0x001078f6`, `0x00107938`, `0x00108398`, `0x0010882a`, `0x0010893a`, `0x00108970`, `0x001089e8`, `0x00108a92` — pre comments naming each function/role.
   - (Dead functions `0x0010596e`/`0x00107d82` have Finding bookmarks/pre comments from thread 19.)
5. Assumptions created or retired: none.
6. New threads: none.
