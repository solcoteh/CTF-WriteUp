# ReallyBadChess - Write-up

## 1. Challenge Summary

The challenge contains a Linux ELF program called `ReallyBadChess` and
two images.

The program looks like a chess game, but it does not play normal chess.
It uses a fixed list of moves. The player must follow the correct move
sequence.

The two images explain how to decode the hidden flag:

-   The king rule gives an uppercase letter.
-   The pawn rule gives a lowercase letter.
-   The chessboard is also a keyboard map.
-   The `H1` square means `BACKSPACE`.

There is one more rule for the final decoding:

-   If the move captures a piece, keep the letter case.
-   If the move does not capture a piece, change the letter case.
-   Run all six `BACKSPACE` commands.

## 2. Reverse Engineering the Program

I checked the decompiled code and found some important functions:

  Function     Purpose
  ------------ ---------------------------------------
  `sub_3b42`   Creates the board and the move tables
  `sub_913c`   Sets the starting board
  `sub_e25e`   Reads and checks the player's move
  `sub_f302`   Makes the BOT move
  `sub_8398`   Checks the expected move sequence

The function `sub_3b42` creates three tables. Each table has 40 entries:

1.  The first table contains the BOT source squares.
2.  The second table contains the expected player moves.
3.  The third table contains the BOT destination squares.

The BOT follows these tables. It does not search for the best chess
move.

## 3. The Hidden Move Rule

The second table contains entries like these:

``` text
ke4
pd5
kc7
ph6
pb5
```

The first letter shows the piece:

-   `k` means king.
-   `p` means pawn.

The next two characters contain the encoded destination square.

The program changes the destination row before comparing the player's
move with the table.

The encoding rule is:

``` text
encoded_row = ((real_row + 4) % 8) + 1
```

To get the real row from the table, use:

``` text
real_row = ((encoded_row + 2) % 8) + 1
```

For example:

``` text
ke4
```

means that the king must move to `E7`.

The program has a special check for these moves. When the piece type and
destination match the table, it can skip the normal chess move check.

**Important:** Enter the destination column in lowercase. For example,
use `e7`, not `E7`. The program compares the original destination letter
with the lowercase letter in the hidden table.

## 4. The Chessboard Keyboard Map

The second image maps every chess square to a keyboard character.

    Rank A   B    C    D    E     F    G    H
  ------ --- ---- ---- ---- ----- ---- ---- -----------
       8 Q   W    E    R    T     Y    U    I
       7 O   P    A    S    D     F    G    H
       6 J   K    L    Z    X     C    V    B
       5 N   M    1    2    3     4    5    6
       4 7   8    9    /    \*    \-   \+   =
       3 {   \[   }    \]   ;     :    '    "
       2 ?   /    .    ,    \<    \>   \#   !
       1 @   \%   \^   &    `\`   \~   \_   BACKSPACE

The piece type controls the first letter case:

-   King: uppercase.
-   Pawn: lowercase.

The capture rule changes this case again. Check the destination square
before the move:

-   If a piece is on the destination square and the move captures it,
    keep the current case.
-   If the destination square is empty, reverse the case.

For example:

-   `w` stays `w` if a piece is captured.
-   `w` becomes `W` if no piece is captured.
-   `E` stays `E` if a piece is captured.
-   `E` becomes `e` if no piece is captured.

## 5. The 40 Player Moves

Start a new game by choosing `N`.

For each move:

1.  Choose `M`.
2.  Enter the source square.
3.  Enter the destination square.

The source square can use uppercase letters. The destination column must
use a lowercase letter.

    Move Source   Destination
  ------ -------- -------------
       1 A1       e7
       2 H1       d8
       3 E7       c2
       4 D8       h1
       5 H1       b8
       6 C2       c8
       7 B8       h6
       8 C8       a3
       9 A3       d8
      10 D8       e2
      11 H6       h1
      12 H1       e5
      13 E5       c8
      14 E2       e5
      15 C8       b8
      16 E5       h1
      17 B8       a1
      18 H1       c5
      19 A1       c6
      20 C5       f8
      21 C6       g1
      22 G1       h6
      23 F8       g4
      24 H6       h1
      25 H1       f4
      26 G4       b4
      27 F4       h1
      28 B4       e7
      29 H1       g1
      30 E7       e2
      31 E2       b3
      32 B3       f4
      33 G1       d3
      34 D3       g3
      35 F4       h1
      36 G3       c8
      37 H1       g5
      38 G5       d7
      39 C8       h2
      40 D7       c3

The BOT replies with its own fixed moves.

## 6. Decode the Hidden Text

Now use the second table, the keyboard map, and the two case rules.

For every entry in the player move table:

1.  Read the piece type (`k` or `p`).
2.  Convert the encoded row to the real row.
3.  Find the character in the keyboard map.
4.  Apply the king or pawn case rule.
5.  Check the destination square before the move.
6.  If the move captures a piece, keep the case.
7.  If the move does not capture a piece, reverse the case.
8.  If the square is `H1`, run `BACKSPACE` and remove the last
    character.

There are six `BACKSPACE` commands. They appear at moves 4, 11, 16, 24,
27, and 35. Apply them in the correct order.

Before applying the capture-based case rule, the decoded text is:

``` text
DrwEb{R3e3@1lY_b-D_<[-]e5S!}
```

After checking captures, reversing the case when there is no capture,
and applying all six `BACKSPACE` commands, the final text is:

``` text
DrWeb{r3E3@1ly_B-d_<[-]E5s!}
```

The case of every letter is important.

## 7. Final Flag

``` text
DrWeb{r3E3@1ly_B-d_<[-]E5s!}
```

I also tried this flag:

``` text
DrWeb{R3e3@1lY_b-D_<[-]e5S!}
```

## 8. Conclusion

This challenge uses reverse engineering and a custom chess cipher.

The main steps are:

-   Find the three hidden move tables in the program.
-   Understand the row transformation used by the move checker.
-   Use the chessboard as a keyboard map.
-   Use the king and pawn rules to choose the first letter case.
-   Keep the case when a move captures a piece.
-   Reverse the case when a move does not capture a piece.
-   Apply all six `BACKSPACE` commands.

The BOT is not a normal chess engine. It follows a fixed move list. The
hidden flag is created by decoding the expected player moves with the
two images and the capture rule.
