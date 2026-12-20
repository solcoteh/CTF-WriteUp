# Thread 23-late-validation-and-result-cluster: What do 0x0010cdbc, 0x0010dcd1, 0x0010e04a, 0x0010e0d1 and 0x0010e25e's remaining helpers do (excluding the main validator/player move already covered), and how do they apply moves, handle promotions/castling, and update history/captures?

## Thread report

1. Answer: This cluster contains capture-vector indexing `FUN_0010cdbc` (returns `begin+index` for status printing), the two already-covered core functions (`FUN_0010cddc` validator, `FUN_0010dcd1` move-application wrapper), new-game allocator `FUN_0010e04a`, dead undo `FUN_0010e0d1`, and the player path `FUN_0010e25e` (covered in thread 15). The remaining helpers used by `FUN_0010e25e` are all previously identified game primitives: color tests `0x1039a8/0x1039cc`, board getter `0x10586a`, glyph printer `0x10c3a1`, turn getter `0x108bb6`, history size `0x1098ee`, string-equality `0x110c1a` (which calls memcmp wrapper `0x110a8f`), validator `0x10cddc`, history append `0x108d28`, apply `0x10dcd1`→`0x104f58`, check wrapper `0x10893a`, verdict `0x108398`, and error setter `0x10c1b3`.
2. Confidence: High — every function in the cluster was read; helpers are linked by call sites and prior thread evidence.
3. Evidence:
   - `0x0010cdbc` (32 B) — `return param_2 + *param_1`: given capture vector object pointer (+0x90 or +0xa8, whose first field is begin pointer) and element index, returns char pointer; called by status printer `0x10c853` at decomp lines 76/88.
   - `0x0010cddc` (3596 B) — full chess validator (thread 16): piece movement B/K/N/P/Q/R, castling rights/path, en-passant, promotion, same-color/self-check; returns 0/1.
   - `0x0010dcd1` (674 B) — move-application wrapper (thread 16): when `param6 != 1`, prints captured/en-passant/castling messages and throws on same-color capture; always calls `FUN_00104f58` to mutate board/captures/history-visible state; `param6=1` skips checks (used by player bypass and bot).
   - `0x0010e04a` (104 B) — new-game wrapper: destroys/deletes old game if `DAT_00116400` nonnull, allocates `0x1038` bytes, constructs via `FUN_00103b42`, stores global pointer; main N/n calls it.
   - `0x0010e0d1` (253 B) — dead undo command (thread 19): checks `FUN_00105812(game)` (`+0x1000`), queues `"Undo is not possible now!\n"` or calls `FUN_001053c2` and queues `"Last move was undone\n"`; no callers.
   - `0x0010e25e` (3461 B) — player move/bypass (thread 15): helper calls in order — source prompt/getline, `0x10586a` board getter, `0x10c3a1` glyph print, `0x108bb6` turn getter, `0x1039a8`/`0x1039cc` color checks, `0x1098ee` history size (expected block2 offset `(n+0x2e)*0x20 = +0x5c0+n*0x20`), `0x110c1a` equality compare, destination bounds/same-square checks, `0x10cddc` validator if bypass false, promotion prompt/validation, `0x108d28` history append, `0x10dcd1` apply, `0x10893a` check test/cosmetic print, `0x108398` verdict/flag writes, `0x10c1b3` error string queue.
   - `0x00110c1a` (136 B) — string equality helper: compares size then `FUN_00110a8f(dataA,dataB,size)==0` (memcmp wrapper), returning 1 if equal; used by player expected-move compare.
   - promotion/castling/en-passant handling summary — `FUN_0010dcd1`/`FUN_00104f58` apply records: promotion record at `+0x1024` writes promoted piece char to destination and stores 3-byte record; castling record `+0x1010` moves rook and stores 20-byte record, updates castling rights; en-passant record `+0x1004` removes the captured pawn and stores 12-byte record; captured pieces pushed to `game+0x90` (White captured list) or `+0xa8` (black captured list).
4. Database writes:
   - `0x0010cdbc` — bookmark `Note` category `Finding` — grouping coverage list for the 6 cluster functions.
   - `0x0010cdbc` — pre comment — capture-vector index helper role.
   - `0x0010e04a` — pre comment — new-game wrapper role.
   - (Existing annotations already cover `0x10cddc`, `0x10dcd1`, `0x10e0d1`, `0x10e25e`, `0x110c1a`, `0x110a8f`, etc. from threads 13, 15, 16, 19, 21.)
5. Assumptions created or retired: none.
6. New threads: none.
