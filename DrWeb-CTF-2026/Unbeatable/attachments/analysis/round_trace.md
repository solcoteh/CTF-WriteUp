# Scramble Password — Round Trace

The clear five-byte data in the source is:

```text
65 02 15 60 A7
```

The assembly routine at `$414B` initializes:

```text
temp_data   = 65 02 15 60
current_byte = A7
current_idx  = 4
```

For each round:

```text
start_bit = current_byte >> 4
bit_count = (current_byte & 0x0F) + 1
```

It toggles that contiguous bit range in `temp_data`. Bit numbering is MSB-first across the 32-bit buffer. It then decrements `current_idx` and, unless the index became negative, swaps `current_byte` with `temp_data[current_idx]`.

| Round | `current_byte` | Start bit | Bit count | `temp_data` after inversion | After swap / next state |
|---:|---:|---:|---:|---|---|
| 1 | `A7` | 10 | 8 | `65 3D D5 60` | `temp=65 3D D5 A7`, next=`60` |
| 2 | `60` | 6 | 1 | `67 3D D5 A7` | `temp=67 3D 60 A7`, next=`D5` |
| 3 | `D5` | 13 | 6 | `67 3A 80 A7` | `temp=67 D5 80 A7`, next=`3A` |
| 4 | `3A` | 3 | 11 | `78 29 80 A7` | `temp=3A 29 80 A7`, next=`78` |
| 5 | `78` | 7 | 9 | `3B D6 80 A7` | index becomes -1; no swap |

At the end, the routine places `current_byte` at the beginning of the output and copies `temp_data` after it:

```text
78 + 3B D6 80 A7
```

Final scrambled value:

```text
78 3B D6 80 A7
```

Input string:

```text
783BD680A7
```

The inverse routine at `$41B8` applies the same bit inversions in reverse order and reverses the byte swaps, recovering:

```text
65 02 15 60 A7
```

