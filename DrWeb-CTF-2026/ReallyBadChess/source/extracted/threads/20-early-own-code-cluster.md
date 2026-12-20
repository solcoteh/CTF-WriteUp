# Thread 20-early-own-code-cluster: What does every own-code function in 0x0010397a-0x0010586a do (including large functions 0x00103b42, 0x00104f58, 0x001053c2 and the constructors/IO/UI helpers), which are reached from main, and which are library-like/diagnostic?

## Thread report

1. Answer: The 12 own-code functions in `0x0010397a`–`0x0010586a` are all game primitives (no library internals): piece-color predicates `0x10397a/0x1039a8/0x1039cc`, captured-piece name formatter `0x1039f0`, game constructor `0x103b42`, destructor `0x104dea`, board-copy helper `0x104f22`, move-state mutator `0x104f58`, undo helper `0x1053c2` (only reachable from dead undo), undo flag predicate `0x105812`, castling-rights getter `0x10582c`, and board getter `0x10586a`. Main/reachable path uses constructor (via `FUN_0010e04a`), `0x10397a/0x1039a8/0x1039cc` (color checks), `0x1039f0` (capture names), `0x104f58` (move application via `FUN_0010dcd1`), `0x10582c/0x10586a` (board/castling reads); `0x104f22` has no caller, and `0x1053c2`/`0x105812` are only tied to dead undo `FUN_0010e0d1`.
2. Confidence: High — each body in the range was decompiled and read; caller/callee links follow inventory.
3. Evidence:
   - `0x0010397a` (46 B) — `isupper(c)==0` -> true for lowercase/Black; base color predicate.
   - `0x001039a8` (35 B) — `!FUN_0010397a(c)` = `isupper(c)` -> uppercase/White piece test; used player turn check/capture naming/validator.
   - `0x001039cc` (36 B) — `FUN_0010397a(c)==1` -> lowercase/Black piece test.
   - `0x001039f0` (308 B) — builds `"White "`/`"Black "` + piece name from `toupper(piece)`: bishop, knight, pawn, queen, rook, else `"unknow piece"`; strings `White `/`Black `/bishop/knight/pawn/queen/rook/unknow piece` referenced; used by `FUN_0010dcd1` capture message.
   - `0x00103b42` (4372 B) — constructor: board template `0x10913c`, history deque ctor `0x10934a`(+0x40), capture vector ctors `0x1093b2`(+0x90,+0xa8), 3×40 string tables (+0xc0/+0x5c0/+0xac0), state fields (`+0x102c=0`, `+0x1030=0`, flags zero, `memcpy(+0xfc0,+0x00,0x40)`, castling rights +0x1028..+0x102b=1). Reachable from main via `0x10e04a` and dead load.
   - `0x00104dea` (312 B) — destructor: frees capture vectors/history deque, destroys 120 `std::string`s in descending loops; reachable from `0x10e04a` and dead load.
   - `0x00104f22` (54 B) — `memcpy(game+0xfc0,param_2,0x40)` board copy; callerCount 0 (dead helper).
   - `0x00104f58` (1130 B) — move-state mutator: reads source/dest chars via `0x1058a0`; handles empty dest + en-passant flag (`param4[0]` -> removes captured pawn, pushes to +0x90/+0xa8, stores record +0x1004); occupied dest pushes captured piece to capture list by turn; sets +0x1001; moves piece, applies promotion record `param6` (writes piece char to dest, stores +0x1024); applies castling record `param5` (moves rook, stores +0x1010); clears castling rights if king/rook moves from corner; toggles turn (`0x108b60`); sets +0x1000=1. Reachable from every applied move via `0x10dcd1`.
   - `0x001053c2` (1032 B) — undo operation: fetches last move via `0x108ef2`, parses via `0x108c08`, reverses destination->source board change (including promotion at +0x1024), toggles turn, restores captured piece from +0xa8/+0x90 or en-passant square +0x1004, restores castling rook via +0x1010, clears +0x1000/+0x1001/+0x1004/+0x1010/+0x1024/+0x1030, pops history via `0x108fc8`. Only caller `FUN_0010e0d1` (dead).
   - `0x00105812` (25 B) — `return *(byte*)(game+0x1000)` undo-available flag; only caller dead undo.
   - `0x0010582c` (62 B) — castling-rights getter: `if (slot==2) return *(byte*)(game+0x102a+color); else return *(byte*)(game+0x1028+color)`.
   - `0x0010586a` (54 B) — board getter `*(byte*)(game + col + row*8 + 0xfc0)` (signature params row then col per callers).
4. Database writes:
   - `0x0010397a` — bookmark `Note` category `Finding` — grouping coverage list for all 12 functions in range.
   - `0x0010397a`, `0x001039a8`, `0x001039cc`, `0x001039f0`, `0x00104dea`, `0x00104f58`, `0x001053c2`, `0x00105812`, `0x0010582c`, `0x0010586a` — pre comments naming each function and role.
   - (Constructor `0x00103b42` and snapshot helper `0x00104f22` already have Finding/comments from thread 14.)
5. Assumptions created or retired: none.
6. New threads: none.
