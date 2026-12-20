# ZIP / WinZip AES Metadata

Observed from `challenge/Unbeatable.zip`:

| Field | Value |
|---|---|
| Entry name | `unbeatable.prg` |
| ZIP local header signature | `0x04034B50` |
| ZIP version needed | `51` (5.1) |
| General-purpose flags | `0x0001` (encrypted) |
| ZIP compression method | `99` (WinZip AES) |
| Compressed size field | `9908` |
| Uncompressed size field | `24652` |
| CRC32 field | `0` (consistent with WinZip AES AE-2) |
| AES extra field ID | `0x9901` |
| AES extra field data | `02 00 41 45 03 08 00` |
| AES version | `2` (AE-2) |
| Vendor | `AE` |
| Strength | `3` (AES-256) |
| Actual compression | `8` (Deflate) |

WinZip AES payload layout:

| Part | Length |
|---|---:|
| Salt | 16 bytes |
| Password verifier | 2 bytes |
| Ciphertext | 9880 bytes |
| Authentication code | 10 bytes |
| **Total** | **9908 bytes** |

Values observed when using password `drweb`:

```text
Salt:                 161c5f775580b4bb6d00f21b19037710
Password verifier:    cc5a
Authentication code:  4e7845ebeb94778388c2
```

Key derivation is PBKDF2-HMAC-SHA1 with 1000 iterations and a 66-byte result (32-byte AES key, 32-byte HMAC key, 2-byte verifier). The verifier and the truncated 10-byte HMAC both validate.

