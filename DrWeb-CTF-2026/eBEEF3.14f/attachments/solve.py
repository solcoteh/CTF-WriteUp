#!/usr/bin/env python3
# Runtime .rodata values (dumped from the live BPF map)
xgfgsfg = [-77,67,-2,-16,-105,-117,-106,-38,-93,83,9,80,5,43,4,91,90,101,-69,103,-114,119,-118,-92]
bnhnf   = [125,-39,47,-13,23,118,-87,68,-11,-28,-72,116,53,-16,97,-28,-107,-91,-4,86,-9,1,49,107]
perm    = [20,22,6,16,8,13,17,10,3,12,19,14,5,11,0,23,2,4,9,21,18,7,15,1]

u8 = lambda v: v & 0xff
secret = bytes(u8(xgfgsfg[i]) ^ u8(bnhnf[perm[i]]) for i in range(24))
print("secret:", secret)

# decoy static rodata for comparison
static_x = bytes.fromhex('be11dde79c93cedd97152f0e03581f1e5b379369993681e6')
b = bytes(u8(v) for v in bnhnf)
print("decoy :", bytes(static_x[i] ^ b[perm[i]] for i in range(24)))
