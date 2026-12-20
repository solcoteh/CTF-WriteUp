# Thread 01-identity: What does the program say it is: name, version, build?

## Thread report

1. Answer: The program identifies itself only through an ASCII-art console banner reading "Really Bad Chess" (print routine `FUN_0010c21f`, banner lines at `0x111480`..`0x111840`); there is no product version or build ID beyond the ELF `.comment` compiler stamp `GCC: (Ubuntu 13.2.0-4ubuntu3) 13.2.0` (address 0x0 in Ghidra's loaded string list, section `.comment`).
2. Confidence: High — the banner byte strings, print caller, ELF exports, and `.comment` section were read directly.
3. Evidence:
   - `0x00111480` — `"======================================================================================================================\n"` top banner border printed by `FUN_0010c21f`.
   - `0x001115e8` — ASCII-art logo line beginning `||     _____    __ ...` (the "Really Bad Chess" title block spans `0x1115e8`–`0x1118a7`).
   - `0x0010c21f` — 15 `std::ostream::operator<<` calls print the whole banner with no version text.
   - `0x00000000` (`.comment` file offset) — `GCC: (Ubuntu 13.2.0-4ubuntu3) 13.2.0`; `readelf -p .comment` confirms section `.comment` holds this string only.
   - `0x00110ca2` — exported symbol `operator+` (std::string helper); exports list has no product/version symbols.
   - `0x001105fc` — main has no version/help path.
4. Database writes:
   - `0x001115e8` — bookmark `Note` category `Identity` — "Identity: ASCII-art product title 'Really Bad Chess' banner line at 0x1115e8; banner lines 0x111480..0x111840 read; no version string."
   - `0x00111480` — bookmark `Note` category `Identity` — top border line of the only product banner, no version.
   - `0x001114f8` — bookmark `Note` category `Identity` — banner rule line; no version.
5. Assumptions created or retired: none.
6. New threads: none.
