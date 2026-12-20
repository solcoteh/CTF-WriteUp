# Memory Map — Unbeatable PRG

PRG load address: `$0801` (first two bytes: `01 08`).

File-offset conversion:

```text
file_offset = memory_address - 0x0801 + 2
```

| Memory range | File offset range | Size | Content |
|---|---:|---:|---|
| PRG header | `0x0000-0x0001` | 2 | Little-endian load address `$0801` |
| `$0801-$0FFF` | `0x0002-0x0800` | 2047 | BASIC startup (`10 SYS 16384`) and zero-filled gap before `$1000` |
| `$1000-$2290` | `0x0801-0x1A91` | 4753 | Music data (`ode_to_64.bin`) |
| `$2291-$2FFF` | `0x1A92-0x2800` | 3439 | Resources and constants |
| `$3000-$3FFF` | `0x2801-0x3800` | 4096 | Custom C64 character set |
| `$4000-$4FFF` | `0x3801-0x4800` | 4096 | Main 6502 program |
| `$5000-$604D` | `0x4801-0x584E` | 4174 | Embedded `sources.txt.gz` member |
| `$604E-$684B` | `0x584F-0x604B` | 2045 | `crackme.sym` symbol table |

## Important symbols

| Symbol | Address | Purpose |
|---|---:|---|
| `start` | `$4000` | Program entry point |
| `main_loop` | `$405F` | Main keyboard polling loop |
| `scancode_to_petscii` | `$4065` | Keyboard scan-code conversion table |
| `string_to_password` | `$40F0` | Convert 10 hex characters to five bytes |
| `char_to_hex_nibble` | `$4113` | Convert one input character to a hex nibble |
| `nibble_to_char` | `$411D` | Convert nibble to C64 character code |
| `password_to_string` | `$4129` | Convert five bytes to ten hex characters |
| `scramble_password` | `$414B` | Forward password transform |
| `descramble_password` | `$41B8` | Inverse password transform |
| `invert_bytestring_fast` | `$4226` | XOR/invert a range of bits in a 4-byte buffer |
| `handle_password_input` | `$4322` | Keyboard input handler |
| `check_password` | `$446B` | Password comparison routine |
| `decode_flag` | `$4479` | XOR-decode the flag |
| `password_string` | `$2305` | Ten-character input buffer |
| `password_data` | `$2310` | Five-byte parsed password buffer |
| `password_data_need` | `$2315` | Five-byte expected data |
| `encoded_flag` | `$22CD` | XOR-encoded flag data |
| `flag_length` | `$22CC` | Number of encrypted flag bytes (20) |
| `temp_data` | `$231A` | Four-byte scratch buffer |
| `invert_table` | `$42DA` | Bit masks used by bit-range inversion |
| `byte_index_table` | `$42C2` | Maps bit index to byte index |
| `invert_rows` | `$42D2` | Bit-offset mask table |

