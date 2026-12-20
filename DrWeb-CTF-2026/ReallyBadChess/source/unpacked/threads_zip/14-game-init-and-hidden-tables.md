# Thread 14-game-init-and-hidden-tables: How is the `game` object laid out and initialized: where are the 120 scripted `std::string` entries (three 40-entry tables), the 8x8 board, turn/state fields, history vector, captured lists and initial piece placement?

## Thread report

1. Answer: `FUN_0010e04a` allocates a 0x1038-byte heap `game` with `operator_new(0x1038)` and calls constructor `FUN_00103b42`, which fills 120 embedded `std::string`s in three 40-entry tables: block1 bot from-squares at `+0xc0` (`pA3`..`rf7`), block2 expected White moves at `+0x5c0` (`ke4`..`kc8`), and block3 bot destinations at `+0xac0` (`pA2`..`rg7`). The live board is at `+0xfc0` (copied by `memcpy` from a 64-byte template at `+0x00` written by `FUN_0010913c`): row0 `K      P`, row1 empty, rows2–3 `pppppppp`, row4 `nnnnnnnn`, row5 `bbbbbbbb`, row6 `rrrrrrrr`, row7 `qqqqkqqq`; state fields are turn `+0x102c=0`, finished `+0x1030=0`, castling rights `+0x1028..+0x102b=1`, flags `+0x1000..+0x1010=0`.
2. Confidence: High — constructor lines 13–158, board initializer, destructor, allocator wrapper, and every table literal were read directly.
3. Evidence:
   - `0x0010e04a` — if `DAT_00116400` nonnull: `FUN_00104dea` destroy + `operator_delete`; then `operator_new(0x1038)`, `FUN_00103b42`, store in `DAT_00116400`.
   - `0x00103b42` — call order: `FUN_0010913c(param_1)` board template at +0x00; `FUN_0010934a(game+0x40)` history vector ctor; `FUN_001093b2(game+0x90)` and `FUN_001093b2(game+0xa8)` capture vector ctors; 40 string ctors +0xc0..+0x5a0 (block1); 40 at +0x5c0..+0xaa0 (block2); 40 at +0xac0..+0xfa0 (block3); `*(dword*)(game+0x102c)=0`; `*(byte*)(game+0x1030)=0`; bytes +0x1000,+0x1001,+0x1002,+0x1003,+0x1004,+0x1010 =0; `memcpy(game+0xfc0, game, 0x40)`; bytes +0x1028..+0x102b=1.
   - `0x0010913c` — 64 byte writes: idx0=0x4b `K`, idx1..6=0x20, idx7=0x50 `P`; idx8..15 spaces; idx0x10..0x1f=0x70 `p`; idx0x20..0x27=0x6e `n`; idx0x28..0x2f=0x62 `b`; idx0x30..0x37=0x72 `r`; idx0x38..0x3f=`qqqqkqqq` (`k` at idx0x3c).
   - `0x00104dea` — destructor calls vector cleanup on +0x90,+0xa8,+0x40 and destroys all 120 strings in three descending loops.
   - `0x00104f22` — `memcpy(param_1+0xfc0, param_2, 0x40)` board copy helper; callerCount 0.
   - block1 table +0xc0 (index: string): 1 `pA3`, 2 `pC3`, 3 `qa8`, 4 `qb8`, 5 `qc8`, 6 `qf8`, 7 `qf8`, 8 `qh8`, 9 `qg8`, 10 `pe3`, 11 `rb7`, 12 `rh7`, 13 `ke8`, 14 `qa7`, 15 `qg4`, 16 `ka1`, 17 `nh5`, 18 `nb5`, 19 `ka2`, 20 `qd7`, 21 `nf5`, 22 `nd5`, 23 `na5`, 24 `ba6`, 25 `bb6`, 26 `bd6`, 27 `be6`, 28 `bf6`, 29 `bg6`, 30 `qb1`, 31 `qa2`, 32 `qb2`, 33 `ka1`, 34 `kh1`, 35 `ka8`, 36 `kh8`, 37 `kc7`, 38 `kh4`, 39 `kd6`, 40 `rf7`.
   - block2 table +0x5c0: 1 `ke4`, 2 `pd5`, 3 `kc7`, 4 `ph6`, 5 `pb5`, 6 `kc5`, 7 `ph3`, 8 `ka8`, 9 `kd5`, 10 `ke7`, 11 `ph6`, 12 `pe2`, 13 `pc5`, 14 `ke2`, 15 `pb5`, 16 `kh6`, 17 `pa6`, 18 `kc2`, 19 `pc3`, 20 `kf5`, 21 `pg6`, 22 `ph3`, 23 `kg1`, 24 `ph6`, 25 `pf1`, 26 `kb1`, 27 `ph6`, 28 `ke4`, 29 `pg6`, 30 `ke7`, 31 `kb8`, 32 `kf1`, 33 `pd8`, 34 `pg8`, 35 `kh6`, 36 `pc5`, 37 `kg2`, 38 `kd4`, 39 `ph7`, 40 `kc8`.
   - block3 table +0xac0: 1 `pA2`, 2 `pC2`, 3 `qd7`, 4 `qa7`, 5 `qa7`, 6 `qa7`, 7 `qa7`, 8 `qa1`, 9 `qg4`, 10 `pe1`, 11 `rg1`, 12 `rb1`, 13 `ka1`, 14 `qb1`, 15 `qb2`, 16 `ka2`, 17 `nc1`, 18 `nc2`, 19 `ka1`, 20 `qa2`, 21 `nc3`, 22 `nb3`, 23 `na3`, 24 `bd4`, 25 `bd3`, 26 `bd2`, 27 `bd1`, 28 `bc4`, 29 `ba4`, 30 `qa8`, 31 `qh8`, 32 `qh1`, 33 `kh1`, 34 `ka8`, 35 `kh8`, 36 `kc7`, 37 `kh4`, 38 `kd6`, 39 `kc3`, 40 `rg7`.
   - `0x0010913c` — board template source; `0x0010934a` history vector ctor; `0x001093b2` capture vector ctor; `0x00109ad4` is a 15-byte no-op cleanup; `0x0010586a` getter computes `game + 0xfc0 + row*8 + col`.
   - `0x00103b42` — flag fields documented via move application `FUN_00104f58`: +0x1000 moved/undo flag, +0x1001 captured-this-move, +0x1004 12-byte en-passant record, +0x1010 20-byte castling record, +0x1024 3-byte promotion record, +0x1028..+0x102b castling rights.
4. Database writes:
   - `0x00103b42` — bookmark `Note` category `Finding` — full constructor/layout/offset/table-base finding.
   - `0x00103b42` — pre comment — constructor layout summary.
   - `0x0010913c` — bookmark `Note` category `Finding` — initial board rows/contents.
   - `0x0010934a` — bookmark `Note` category `Finding` — history vector constructor at +0x40.
   - `0x001093b2` — bookmark `Note` category `Finding` — capture vector constructor at +0x90/+0xa8.
   - `0x00110e04a` (correct address `0x0010e04a`) — bookmark `Note` category `Finding` — new-game allocator/destructor wrapper.
   - `0x00104dea` — bookmark `Note` category `Finding` — destructor cleanup loops.
   - `0x00104f22` — bookmark `Note` category `Finding` — 0x40-byte board copy helper.
   - `0x00109ad4` — bookmark `Note` category `Finding` — no-op.
   - `0x001105fc` — pre comment — game object offset map/context; hidden tables are heap-embedded (no static table base).
5. Assumptions created or retired: none.
6. New threads: none.
