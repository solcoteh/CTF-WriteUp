# 1_wanna_b3_a_r0ck5tar

## Overview

- **Category:** General Skills
- **Difficulty:** Medium
- **Event:** picoCTF 2019
- **Author:** Alex Bushkin

## Description

> I wrote you another song. Put the flag in the academy{} flag format.

File: [attachments/lyrics.txt](attachments/lyrics.txt)

## Solution

The file is a Rockstar program with input (`Listen to ...`) and conditions (`If ...`).

Reading the important lines:

```text
A guitar is a six-string
Tommy's been down
Music is a billboard-burning razzmatazz!
Listen to the music
If the music is a guitar
Say "Keep on rocking!"
Listen to the rhythm
If the rhythm without Music is nothing
Tommy is rockin guitar        -> 66  (B)
Shout Tommy!
Music is amazing sensation    -> 79  (O)
Jamming is awesome presence   -> 78  (N)
Scream Music!
Scream Jamming!
Tommy is playing rock         -> 74  (J)
Scream Tommy!
They are dazzled audiences    -> 79  (O)
Shout it!
Rock is electric heaven       -> 86  (V)
Scream it!
Tommy is jukebox god          -> 73  (I)
Say it!
```

The printed values are:

```text
66 79 78 74 79 86 73
```

Convert to ASCII:

```python
print(''.join(chr(n) for n in [66,79,78,74,79,86,73]))
```

Output:

```text
BONJOVI
```

## Flag

```text
academy{BONJOVI}
```

## What We Learned

- Rockstar uses poetic numbers (word lengths) and lyric-style control flow.
- You don't always need to fully execute the program; reading the key `Shout/Scream/Say` outputs can be enough.
- Input checks can be ignored when the goal is just to recover the printed flag.
