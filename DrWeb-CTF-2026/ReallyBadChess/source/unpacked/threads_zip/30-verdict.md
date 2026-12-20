# Thread 30-verdict: Which final verdict does the evidence support: benign game, potentially unwanted, malicious, or undetermined; and is it winnable?

## Thread report

1. Answer: Final verdict: **benign game**. Candidates separated by evidence: malicious (hidden execution of unverified payload, persistence/theft/network/privilege without consent) — none: only fixed `system("clear")` and `system("echo -n <glyph>")` constants, no network, no persistence/autostart reachable, no privilege, no crypto, no anti-analysis, no high-risk memory; potentially unwanted (visible offers/consent issues) — no: user sees menu, Q quits, bot reply is announced, dead save/load/undo never reachable; benign (behavior matches product identity) — yes: native console chess game matching the banner and UI, with scripted hidden tables/verdict. Game verdict: ordinary chess cannot win (non-standard board and verdict ignores checkmate); the game is winnable only via the hidden 40-move scripted line (typed `e7 d8 c2 h1 b8 c8 h6 a3 d8 e2 h1 e5 c8 e5 b8 h1 a1 c5 c6 f8 g1 h6 g4 h1 f4 b4 h1 e7 g1 e2 b3 f4 d3 g3 h1 c8 g5 d7 h2 c3`, sources `A1 H1 E7 D8 H1 C2 B8 C8 A3 D8 H6 H1 E5 E2 C8 E5 B8 H1 A1 C5 C6 G1 F8 H6 H1 G4 F4 B4 H1 E7 E2 B3 G1 D3 F4 G3 H1 G5 C8 D7`), plus the move-40 rejected-M bot-turn quirk; lowercase destination columns needed.
2. Confidence: High — all 208 own functions, 120 hidden table strings, data/globals, UI/system paths, dead code, and the original binary's end-to-end win were verified against the database evidence.
3. Evidence:
   - Identity/product: `0x10c21f` banner `0x1115e8`, GCC `.comment`; no other product/version metadata.
   - Main/UI/consent: `0x1105fc` loop, `0x10c57c` menu, `0x10c5a0` error flush, `0x10c853` status, `0x10ccce`/`0x10c5ef` board, `0x10c205` clear, `0x10c3a1` glyph echo; Q exits; no save/load/undo command.
   - Game/init/hidden tables: `0x103b42` 0x1038 object + 3×40 strings (+0xc0/+0x5c0/+0xac0), `0x10913c` initial board, `0x10934a` history deque, `0x1093b2` capture vectors, `0x10e04a` new game.
   - Player/bot/verdict: `0x10e25e` expected-move bypass compare + row map, `0x10cddc` full validator, `0x10dcd1`/`0x104f58` apply, `0x108398` verdict, `0x10f302` blind scripted bot, `0x10893a` cosmetic check.
   - Flag producers/readers: `0x10e25e`/`0x10f302` set `DAT_00116408`/`DAT_00116409`, main `0x1105fc` prints `0x112268` White win or `0x112230` Black win and exits(0).
   - Negative capabilities: no persistence (only dead save `0x10f6fb`), no persistence-run-later, no privilege, no network (75 imports/strings), no execution beyond fixed clear/echo (`0x10c205`/`0x10c3a1`), no high-risk memory, no crypto, no anti-analysis.
   - Dead code: `0x10f6fb` save, `0x10fa2b` load, `0x10e0d1` undo, `0x10596e` attack scanner, `0x107d82` castling scanner — all zero real callers/unreachable.
   - Coverage: 359 total functions = 208 own + 69 PLT + 75 external stubs + 6 startup/init + 1 `_DT_FINI`; all data/globals mapped; original-binary win check exited 0 with White win message.
4. Database writes:
   - `0x00103890` — bookmark `Note` category `Verdict` — final benign-game verdict, behavior addresses, negative capability evidence, winnability and 40-move line.
   - (Supporting `Finding`/`Coverage`/`Identity` bookmarks and pre/post comments persist at all listed addresses from threads 01–29.)
5. Assumptions created or retired: none.
6. New threads: none.
