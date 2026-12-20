# Flag Decode — XOR Table

`decode_flag` at `$4479` processes 20 bytes from `encoded_flag` and reuses the ten bytes of `password_string` cyclically.

Formula:

```text
plain[i] = encoded_flag[i] XOR password_string[i % 10]
```

The entered password is `783BD680A7`. The C64 keyboard table stores letters A-F as screen-code values `$01-$06`, while digits retain their `$30-$39` values. The ten-byte XOR key is therefore:

```text
37 38 33 02 04 36 38 30 01 37
```

| i | Encoded byte | Key byte | XOR result | Character |
|---:|---:|---:|---:|:---:|
| 0 | `73` | `37` | `44` | `D` |
| 1 | `2A` | `38` | `12` | `r` |
| 2 | `64` | `33` | `57` | `W` |
| 3 | `07` | `02` | `05` | `e` |
| 4 | `06` | `04` | `02` | `b` |
| 5 | `04` | `36` | `32` | `2` |
| 6 | `08` | `38` | `30` | `0` |
| 7 | `02` | `30` | `32` | `2` |
| 8 | `35` | `01` | `34` | `4` |
| 9 | `0B` | `37` | `3C` | `{` |
| 10 | `3C` | `37` | `0B` | `k` |
| 11 | `0B` | `38` | `33` | `3` |
| 12 | `00` | `33` | `33` | `3` |
| 13 | `12` | `02` | `10` | `p` |
| 14 | `35` | `04` | `31` | `1` |
| 15 | `38` | `36` | `0E` | `n` |
| 16 | `0E` | `38` | `36` | `6` |
| 17 | `25` | `30` | `15` | `u` |
| 18 | `11` | `01` | `10` | `p` |
| 19 | `09` | `37` | `3E` | `}` |

Raw decoded C64 screen-code bytes:

```text
44 12 57 05 02 32 30 32 34 3C
0B 33 33 10 31 0E 36 15 10 3E
```

Interpreting those bytes with the challenge's mixed C64 screen-code character mapping gives:

```text
DrWeb2024{k33p1n6up}
```

