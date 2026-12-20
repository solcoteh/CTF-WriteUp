# Thread 08-capability-crypto: What does the code do with cryptography, or is it absent?

## Thread report

1. Answer: Cryptographic capability is absent. No crypto imports, key material, cipher constants, Base64/hex blob, hashing, random, or encoding loop exists; the only obfuscation is the trivial ASCII row-character remap `67812345` in move matching.
2. Confidence: High — the 75-import list, complete string set, and all own-code functions (including hidden table constructor, player path, bot, verdict, save/load) were read.
3. Evidence:
   - `0x001105fc` — main and helpers contain no transform on buffers beyond string compare/concatenate.
   - `0x0010e25e` — destination match builds `tolower(piece) + raw_col + ((raw_row - 0x2c) % 8 + '1')`; arithmetic remap only.
   - `0x00103b42` — constructor embeds 120 plaintext move strings; no decoding/key.
   - `0x0010f6fb` / `0x0010fa2b` — dead save/load writes/reads plaintext lines and compares text; no crypto.
   - imports — no `EVP_*`, `Crypt*`, `AES*`, `RSA*`, `SHA*`, `MD5`, `rand`, `getrandom`, OpenSSL symbols; only standard C++/libc.
   - strings — no Base64 alphabet (`ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/`) or key-like hex.
4. Database writes:
   - `0x001105fc` — pre comment — "no crypto: read ...; checked 75 imports and all strings; no encryption/hashing/decryption/encoding/key schedule; 67812345 is ASCII remap."
5. Assumptions created or retired: none.
6. New threads: none.
