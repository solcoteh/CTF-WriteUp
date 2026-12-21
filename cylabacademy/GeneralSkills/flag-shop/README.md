# flag_shop

## Overview

This is a **General Skills** challenge from **picoCTF 2019**, made by *Danny*.

You connect to a small shop program. You start with 1,100 coins. The real "1337 Flag" costs 100,000 coins, and a cheap knockoff flag costs 900. You cannot earn coins, but the shop does the price maths in a 32-bit signed integer - and that integer can overflow.

## Goal

Understand signed integer overflow and use it to buy the expensive flag.

## Tools Used

| Tool | What it does |
| --- | --- |
| `nc` | Connects to the shop. |
| `python` | Optional: computes overflow values. |

## Important Concepts

- **32-bit signed integer:** stores values from -2,147,483,648 to 2,147,483,647.
- **Overflow:** when a result is too big, it wraps around to the negative side.
- **Total cost = quantity x price:** a large quantity gives a negative total.

Example:

```text
900 x 3,000,000 = 2,700,000,000
2,700,000,000 is too big for a signed 32-bit int,
so it wraps to 2,700,000,000 - 4,294,967,296 = -1,594,967,296
```

Then `balance = balance - total` becomes `balance = 1100 - (-1594967296) = 1,594,968,396`.

## Step-by-Step Explanation

![The flag_shop challenge page](images/challenge-overview.png)

### Step 1: Connect

```bash
nc xebec.cylabacademy.net <port>
```

```text
Welcome to the flag exchange
1. Check Account Balance
2. Buy Flags
3. Exit
```

### Step 2: Buy the cheap flag with a huge quantity

```text
Enter a menu selection: 2
1. Defintely not the flag Flag
2. 1337 Flag
Choose: 1
These knockoff Flags cost 900 each, enter desired quantity: 3000000
```

```text
The final cost is: -1594967296
Your current balance after transaction: 1594968396
```

### Step 3: Buy the real flag

```text
2       (Buy Flags)
2       (1337 Flag)
1       (buy one)
```

```text
YOUR FLAG IS: academy{m0n3y_bag5_87261a37}
```

### Step 4: Do it in one connection

The balance resets when you reconnect, so all steps must happen in the same session:

```text
2 1 3000000 2 2 1
```

## Result

```text
academy{m0n3y_bag5_87261a37}
```

## What We Learned

- Signed integers wrap around instead of growing forever.
- Money or balance calculations must use checked or big-number arithmetic.
- A negative price can turn a purchase into free money.

## Defensive Note

Validate quantities (positive, reasonable), use 64-bit or arbitrary-precision values, and never trust a total computed from user input without bounds checks.
