# Rust fixme 2

## Overview

This is an easy **General Skills** challenge from **picoCTF 2025**, made by *Taylor McCampbell*.

The Rust saga continues. This program has a **borrow checker** problem: a function wants to change a `String`, but it receives an immutable reference.

## Goal

Learn the difference between `&String` (read only) and `&mut String` (read and write).

## Tools Used

| Tool | What it does |
| --- | --- |
| `cargo` / `rustc` | Compile and run. |
| A text editor | Fix the code. |

## Important Concepts

- **Ownership:** each value in Rust has one owner.
- **Borrowing:** you can lend a value with `&`.
- **Immutable borrow:** `&T` - you can read, not change.
- **Mutable borrow:** `&mut T` - you can change it.
- **`push_str`:** adds text to the end of a `String`. It needs a mutable borrow.

## Step-by-Step Explanation

![The Rust fixme 2 challenge page](images/challenge-overview.png)

### The broken code

```rust
fn decrypt(encrypted_buffer: Vec<u8>, borrowed_string: &String) {
    ...
    borrowed_string.push_str("PARTY FOUL! Here is your flag: ");
}

let party_foul = String::from("Using memory unsafe languages is a: ");
decrypt(encrypted_buffer, &party_foul);
```

`push_str` changes the string, but `&String` does not allow changes.

### The fixes

```rust
fn decrypt(encrypted_buffer: Vec<u8>, borrowed_string: &mut String) {
```

```rust
let mut party_foul = String::from("Using memory unsafe languages is a: ");
decrypt(encrypted_buffer, &mut party_foul);
```

### Recovering the flag

The same `xor_cryptor 1.2.3` library with the key `CSUCKS` decrypts the `hex_values` array. A small local program prints:

## Result

```text
academy{4r3_y0u_h4v1n5_fun_y31?}
```

## What We Learned

- `&mut` allows a function to modify the caller's value.
- A variable must be declared `mut` to be borrowed mutably.
- The compiler error messages in Rust are usually very specific; read them.
