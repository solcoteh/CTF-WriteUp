# Neuron Meet 2D-0

## Overview

- **Category:** Artificial Intelligence
- **Difficulty:** Easy
- **Event:** AI Foundations I
- **Author:** LT 'syreal' Jones

## Description

> Probe a 2D perceptron over the network. Send it pairs of numbers (x, y) and watch whether the neuron fires or not. Use those responses to figure out the decision boundary, then line up the last eight outputs to read the ASCII for p (01110000) and you'll earn the flag.

## Solution

Connect to the instance:

```bash
nc chatelaine.cylabacademy.net 12858
```

The service evaluates a perceptron:

```text
Output rule: w1*x + w2*y + b >= 0 -> 1, else 0.
Goal: make the last 8 outputs read 01110000 (ASCII 'p').
```

Probe a few points to find which side fires:

```text
(0,0)  -> 0
(1,0)  -> 0
(0,1)  -> 0
(5,5)  -> 1
```

So we can produce `0` with points like `(0,0)/(0,1)` and `1` with points like `(5,5)/(6,6)` (no back-to-back identical pair).

Target sequence: `01110000` (ASCII `p` = 112 = 0b01110000).

Send 8 inputs in that order:

```text
0 0   -> 0   (0)
5 5   -> 1   (01)
6 6   -> 1   (011)
5 5   -> 1   (0111)
0 0   -> 0   (01110)
0 1   -> 0   (011100)
0 0   -> 0   (0111000)
0 1   -> 0   (01110000)
```

The service responds:

```text
Pattern matched! ASCII 'p' unlocked. Here is your flag:
academy{2d_n3ur0n_m3t_892056ff}
```

## Flag

```text
academy{2d_n3ur0n_m3t_892056ff}
```

## What We Learned

- A perceptron is a linear classifier: it outputs 1/0 based on which side of a boundary a point falls on.
- By probing inputs, you can infer the decision region without knowing weights.
- Binary sequences can encode ASCII characters (here `01110000` = `p`).
