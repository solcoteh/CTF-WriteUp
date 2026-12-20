# Known-Plaintext Recovery of the 64-byte XOR key

`liblastLib.so` uses `key[index & 0x3f]`, so the repeating key length is 64 bytes. The first 64 bytes of the reconstructed file are the SQLite database header and are known from the SQLite file format and the observed header fields.

Let `C` be the first 64 bytes of `assets/wtf1.db`, `P` the known SQLite header, and `K` the unknown repeating key:

```text
P = C XOR K
K = C XOR P
```

The 64-byte known header used by the script is:

```text
53514c69746520666f726d6174203300100001010040202000000006000000070000000000000000000000010000000400000000000000000000000100000000
```

The recovered key is:

```text
daa45969ab30b942d9a45930b930b90a6973bf30b950f93dabe4d950f9107978a933bf50f9d0f978a9e4d9d0f9d0f95befe4d9d0f970b929abf3bf70b970b970
```

The script does not depend on the previously generated `outBd.db`; it derives the key from the encrypted asset and the known header, then reconstructs the complete database.
