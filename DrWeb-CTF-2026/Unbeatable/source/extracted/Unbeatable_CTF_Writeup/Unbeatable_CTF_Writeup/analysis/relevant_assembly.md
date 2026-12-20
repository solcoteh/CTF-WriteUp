# Relevant Assembly Excerpts

The complete original assembly source is in `../extracted/sources.txt`. This file collects the routines directly involved in parsing, scrambling, checking and decoding the password/flag.

## `string_to_password` — `$40F0`

```asm
string_to_password:
{
    ldy #9
    ldx #4
!:
    lda password_string,y
    jsr char_to_hex_nibble
    sta password_data,x
    dey
    lda password_string,y
    jsr char_to_hex_nibble
    asl
    asl
    asl
    asl
    ora password_data,x
    sta password_data,x
    dey
    dex
    bpl !-
    rts
}
```

The routine walks the ten-character string from right to left, converts two nibbles and stores one byte in `password_data`.

## `char_to_hex_nibble` — `$4113`

```asm
char_to_hex_nibble:
{
    cmp #$30
    bcc from_letter
    // is digit => convert to [0-9]
    sbc #$30
    rts
from_letter:
    // is letter => convert to [a-f]
    adc #09
    rts
}
```

The keyboard table returns C64 screen-code values `$01-$06` for A-F. The `adc #09` path converts them to numeric nibbles `$0A-$0F`.

## `scramble_password` — `$414B`

```asm
scramble_password:
{
    lda password_data
    sta temp_data
    lda password_data+1
    sta temp_data+1
    lda password_data+2
    sta temp_data+2
    lda password_data+3
    sta temp_data+3
    // init index
    lda #4
    sta current_idx
    lda password_data+4
    sta current_byte
next_round:
    lda current_byte
    tax
    and #$0f
    tay
    // add 1 so [0:15] => [1:16]
    iny
    txa
    and #$f0
    lsr
    lsr
    lsr
    lsr
    tax
    jsr invert_bytestring_fast

    dec current_idx
    bmi end_rounds

    // move to the next byte
    ldx current_idx
    ldy current_byte
    lda temp_data,x
    sta current_byte
    tya
    sta temp_data,x
    jmp next_round
end_rounds:
    // copy temp_data to data back
    lda current_byte
    sta password_data
    lda temp_data
    sta password_data+1
    lda temp_data+1
    sta password_data+2
    lda temp_data+2
    sta password_data+3
    lda temp_data+3
    sta password_data+4
    rts
}
```

The comments for a swap of indexes 1 and 3 are present in the source but commented out; they are not executed.

## `descramble_password` — `$41B8`

```asm
descramble_password:
{
    lda password_data
    sta current_byte
    lda password_data+1
    sta temp_data
    lda password_data+2
    sta temp_data+1
    lda password_data+3
    sta temp_data+2
    lda password_data+4
    sta temp_data+3
    lda #$ff
    sta current_idx
decode_next:
    lda current_byte
    tax
    and #$0f
    tay
    iny
    txa
    lsr
    lsr
    lsr
    lsr
    tax
    jsr invert_bytestring_fast

    inc current_idx
    lda current_idx
    cmp #4
    bcs end_decode

    tax
    ldy current_byte
    lda temp_data,x
    sta current_byte
    tya
    sta temp_data,x
    jmp decode_next
end_decode:
    lda current_byte
    sta password_data+4
    lda temp_data
    sta password_data
    lda temp_data+1
    sta password_data+1
    lda temp_data+2
    sta password_data+2
    lda temp_data+3
    sta password_data+3
    rts
}
```

The function starts the index at `$FF`; the first `inc` wraps it to zero. It applies the inverse rounds and reconstructs the five-byte value.

## `invert_bytestring_fast` — `$4226`

```asm
invert_bytestring_fast:
{
    stx bit_index
    sty bit_count
    lda byte_index_table,x
    sta byte_index
    txa
    and #$07
    sta temp_bit_index
    clc
    adc bit_count
    adc #7
    and #$18
    cmp #$18
    beq handle_three
    cmp #$10
    beq handle_two
    // handle one byte
    ldx temp_bit_index
    lda invert_rows,x
    dec bit_count
    ora bit_count
    tay
    ldx byte_index
    lda temp_data,x
    eor invert_table,y
    sta temp_data,x
    rts
handle_two:
    ldx temp_bit_index
    lda invert_rows,x
    ora #$07
    tay
    ldx byte_index
    lda temp_data,x
    eor invert_table,y
    sta temp_data,x
    lda bit_count
    clc
    adc temp_bit_index
    adc #-9
    tay
    lda temp_data+1,x
    eor invert_table,y
    sta temp_data+1,x
    rts
handle_three:
    ldx temp_bit_index
    lda invert_rows,x
    ora #$7
    tay
    ldx byte_index
    lda temp_data,x
    eor invert_table,y
    sta temp_data,x
    lda temp_data+1,x
    eor #$ff
    sta temp_data+1,x
    lda bit_count
    clc
    adc temp_bit_index
    adc #-17
    tay
    lda temp_data+2,x
    eor invert_table,y
    sta temp_data+2,x
    rts
}
```

The routine chooses whether the bit range fits in one, two or three bytes and XORs the appropriate masks from `invert_table`.

## `check_password` — `$446B`

```asm
check_password:
{
    ldx #5
loop:
    dex
    beq !+
    lda password_data,x
    cmp password_data_need,x
    beq loop
!:
    rts
}
```

Because `beq` is tested immediately after `dex`, the routine exits when X reaches zero before comparing index 0. Only indexes 4 through 1 are checked.

## `decode_flag` — `$4479`

```asm
decode_flag:
{
    ldx #0
loop_reset_y:
    ldy #0
loop:
    lda encoded_flag,x
    eor password_string,y
    sta encoded_flag,x
    inx
    cpx flag_length
    bcs !+
    iny
    cpy #10
    bcc loop
    jmp loop_reset_y
!:
    // screen clearing code omitted here
    TypeTextAtPosition(encoded_flag, 10, 20)
    TypeTextAtPosition(congrats, 9, 18)
    rts
}
```

The routine XORs 20 encoded bytes with the ten-byte input buffer, restarting the key index after every ten bytes.

