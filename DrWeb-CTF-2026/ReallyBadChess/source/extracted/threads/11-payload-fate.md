# Thread 11-payload-fate: What happens to each file or buffer it reads, writes, drops or decodes (and to anything passed to `system`)?

## Thread report

1. Answer: Every data path ends in either console text/state or the dead `.dat` save/load file. `system()` receives only static `.rodata` constants (`clear`, `echo -n <glyph>`); stdin menu/move strings only feed game logic/history; the dead save writes plaintext moves+timestamp to `<name>.dat` and the dead load reads/validates/replays them—no downloaded/dropped/decoded payload is executed.
2. Confidence: High — all producers/sinks were read and traced.
3. Evidence:
   - `0x0010c205` — producer static `"clear"` at `0x111479` -> sink `system()`.
   - `0x0010c3a1` — producer static strings `0x1118ba`..`0x11193e` (`echo -n` glyphs) -> sink `fflush(stdout); system()`. No input bytes concatenated.
   - `0x001105fc` — producer `std::getline(std::cin)` menu -> length==1 check -> N/M/Q dispatch; no shell/file call. `std::getline` inside `FUN_0010e25e` produces source/destination squares stored in game history; verdict uses them only for string compare.
   - `0x0010f6fb` — dead save: producer filename from `getline(std::cin)` + `.dat`, ctime timestamp, history strings -> sink `std::ofstream` write; no later execution. Marked Finding at address.
   - `0x0010fa2b` — dead load: producer `std::ifstream` read `<name>.dat` -> validation (`FUN_0010cddc`/`FUN_0010dcd1`) -> state replay; never executed as code. Marked Finding at address.
4. Database writes:
   - `0x0010f6fb` — bookmark `Note` category `Finding` — dead save producer/sink, no execution.
   - `0x0010fa2b` — bookmark `Note` category `Finding` — dead load producer/sink, no hidden payload.
   - `0x001105fc` — pre comment — full payload-fate summary for menu/move, system constants, square output, save/load.
5. Assumptions created or retired: none.
6. New threads: none.
