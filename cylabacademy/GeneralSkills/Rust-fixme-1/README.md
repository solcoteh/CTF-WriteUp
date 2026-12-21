# Rust fixme 1

## Overview

This is an easy **General Skills** challenge from **picoCTF 2025**, made by *Taylor McCampbell*.

You get a small Rust program. It decrypts a hidden flag with the `xor_cryptor` library, but it has three syntax mistakes. Fix them and the flag appears.

## Goal

Learn basic Rust syntax: semicolons, `return`, and format strings.

## Tools Used

| Tool | What it does |
| --- | --- |
| `rustc` / `cargo` | Compile and run Rust code. |
| A text editor | Fix the code. |

## Important Concepts

- **Semicolon:** most Rust statements end with `;`.
- **`return`:** exits a function early.
- **`println!` format string:** `{}` prints a value, `{:?}` prints the debug form.
- **`let key = String::from("CSUCKS");`** creates a `String`.

## Step-by-Step Explanation

![The Rust fixme 1 challenge page](images/challenge-overview.png)

### The broken code

```rust
let key = String::from("CSUCKS") // How do we end statements in Rust?

if res.is_err() {
    ret; // How do we return in rust?
}

println!(
    ":?", // How do we print out a variable in the println function?
    String::from_utf8_lossy(&decrypted_buffer)
);
```

### The three fixes

```rust
let key = String::from("CSUCKS");
```

```rust
if res.is_err() {
    return;
}
```

```rust
println!(
    "{}",
    String::from_utf8_lossy(&decrypted_buffer)
);
```

### Why these are the fixes

- Rust needs the `;` after the `let` statement.
- The keyword is `return`, not `ret`.
- `{}` is a placeholder. `":?"` is plain text, so the value would not be printed.

### Recovering the flag

The program uses `xor_cryptor = "1.2.3"`. Instead of running the challenge binary, we can use the same library in our own small program:

```rust
use xor_cryptor::XORCryptor;

fn main() {
    let key = String::from("CSUCKS");
    let hex_values = ["71", "35", "11", "73", ...];
    let encrypted: Vec<u8> = hex_values.iter()
        .map(|h| u8::from_str_radix(h, 16).unwrap())
        .collect();
    let xrc = XORCryptor::new(&key).unwrap();
    println!("{}", String::from_utf8_lossy(&xrc.decrypt_vec(encrypted)));
}
```

## Result

```text
academy{4r3_y0u_4_ru$t4c30n_n0w?}
```

## What We Learned

- A missing semicolon is a common beginner error.
- `return;` leaves a function; `ret` is not a keyword.
- Format strings control how values print.
- Reading a library's source tells you what it really does.
