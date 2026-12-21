# Rust fixme 3

## Overview

This is an easy **General Skills** challenge from **picoCTF 2025**, made by *Taylor McCampbell*.

The third part of the Rust saga is about **unsafe** code. The program calls `std::slice::from_raw_parts`, which is an `unsafe` function, but the `unsafe` block is commented out.

## Goal

Learn why Rust requires `unsafe` for raw pointer operations, and fix the code.

## Tools Used

| Tool | What it does |
| --- | --- |
| `cargo` / `rustc` | Compile and run. |
| A text editor | Fix the code. |

## Important Concepts

- **`unsafe`:** a block where Rust allows operations the compiler cannot check, such as dereferencing raw pointers.
- **Raw pointer:** a plain memory address (`*const T`).
- **`from_raw_parts(ptr, len)`:** builds a slice from a pointer and a length. It is unsafe because the programmer must promise that the memory is valid.

## Step-by-Step Explanation

![The Rust fixme 3 challenge page](images/challenge-overview.png)

### The broken code

```rust
    // unsafe {
        let decrypted_buffer = xrc.decrypt_vec(encrypted_buffer);
        let decrypted_ptr = decrypted_buffer.as_ptr();
        let decrypted_len = decrypted_buffer.len();
        let decrypted_slice = std::slice::from_raw_parts(decrypted_ptr, decrypted_len);
        borrowed_string.push_str(&String::from_utf8_lossy(decrypted_slice));
    // }
```

### The fix

Remove the comment marks around the `unsafe` block (or wrap only the `from_raw_parts` call):

```rust
    unsafe {
        let decrypted_buffer = xrc.decrypt_vec(encrypted_buffer);
        let decrypted_ptr = decrypted_buffer.as_ptr();
        let decrypted_len = decrypted_buffer.len();
        let decrypted_slice = std::slice::from_raw_parts(decrypted_ptr, decrypted_len);
        borrowed_string.push_str(&String::from_utf8_lossy(decrypted_slice));
    }
```

### Recovering the flag

The encrypted bytes are decrypted with `xor_cryptor 1.2.3` and the key `CSUCKS`.

## Result

```text
academy{n0w_y0uv3_f1x3d_1h3m_411}
```

## What We Learned

- `unsafe` tells the compiler "I checked this myself".
- Raw pointers bypass Rust's normal safety checks.
- Prefer safe alternatives (`&decrypted_buffer[..]`) when they exist.
- Even memory-safe languages need care around low-level operations.
