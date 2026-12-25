# Smart_Overflow

## Overview

- **Category:** Blockchain
- **Difficulty:** Medium
- **Event:** picoCTF 2026
- **Author:** OB

> Note: No Easy Blockchain challenge was available in the library at the time of writing; this is the easiest available.

## Description

> Welcome! The contract tracks balances using uint256 math. It should be impossible to get the flag...

Contract: `IntOverflowBank.sol`

## Solution

The contract (Solidity `^0.6.12`, no SafeMath):

```solidity
function deposit(uint256 amount) external {
    uint256 oldBalance = balances[msg.sender];
    balances[msg.sender] = balances[msg.sender] + amount;

    emit Deposit(msg.sender, amount);
    if (!revealed && balances[msg.sender] < amount) {
        revealed = true;
        emit FlagRevealed(flag);
    }
}
```

The addition can overflow in Solidity 0.6.x. If we make the balance wrap around to a small value, the condition `balances[msg.sender] < amount` becomes true and the flag is revealed.

Exploit:
1. Deposit `1` so balance becomes 1.
2. Deposit `2^256 - 1` (max uint256). The addition `1 + (2^256 - 1)` wraps to `0` (mod 2^256), so `0 < 2^256-1` is true.
3. Call `getFlag()`.

Example with Python + `eth_account` (RPC/contract/key from the challenge instance page):

```python
from eth_account import Account
import json, urllib.request, time
from eth_utils import keccak

RPC='http://<host>:<port>'
CONTRACT='0x<contract>'
PLAYER='0x<player>'
PK='0x<private_key>'

# send deposit(1), then deposit(uint256_max), then eth_call getFlag()
```

After the overflow deposit, `getFlag()` returned:

```text
academy{Sm4r7_OverFL0ws_ExI5t_030e799e}
```

## Flag

```text
academy{Sm4r7_OverFL0ws_ExI5t_030e799e}
```

## What We Learned

- Solidity versions before 0.8.0 do not check integer overflow/underflow by default.
- Use SafeMath (0.6.x) or Solidity >=0.8 checked arithmetic.
- State-changing logic should not rely on wraparound side effects for security decisions.
