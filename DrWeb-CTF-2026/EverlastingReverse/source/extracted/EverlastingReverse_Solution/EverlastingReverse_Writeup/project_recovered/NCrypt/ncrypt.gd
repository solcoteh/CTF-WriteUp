class_name NCrypt extends Node
const B32 : int = 4294967295
const U32_SHIFTS = [24, 16, 8, 0]
const U64_SHIFTS = [56, 48, 40, 32, 24, 16, 8, 0]
const U64_SHIFTS_INV = [0, 8, 16, 24, 32, 40, 48, 56]
static func hex_to_raw(a_in : String) -> PackedByteArray :
    var out : PackedByteArray = PackedByteArray()
    var hs : String = "0x00"
    for i in range(0, a_in.length(), 2) :
        hs[2] = a_in[i]
        hs[3] = a_in[i + 1]
        out.append(hs.hex_to_int() & 255)
    return out
static func raw_to_hex(a_in : PackedByteArray) -> String :
    var hex : String = ""
    for i in range(a_in.size()) :
        hex += "%02x" % (a_in[i] & 255)
    return hex
static func int_to_hex(a_in : int) -> String :
    var hex : String = ""
    for i in U64_SHIFTS :
        hex += "%02x" % ((a_in >> i) & 255)
    return hex
static func rotr32(n : int, r : int) -> int :
    n = n & B32
    r = r & 31
    if (r == 0) : return n
    return ((n >> r) & B32) | ((n << (32 - r)) & B32)
static func rotl32(n : int, r : int) -> int :
    n = n & B32
    r = r & 31
    if (r == 0) : return n
    return (((n << r) & B32) | ((n >> (32 - r)) & B32)) & B32
const _rotl64_mask : Array = [
    0,
    9223372036854775807,
    4611686018427387903,
    2305843009213693951,
    1152921504606846975,
    576460752303423487,
    288230376151711743,
    144115188075855871,
    72057594037927935,
    36028797018963967,
    18014398509481983,
    9007199254740991,
    4503599627370495,
    2251799813685247,
    1125899906842623,
    562949953421311,
    281474976710655,
    140737488355327,
    70368744177663,
    35184372088831,
    17592186044415,
    8796093022207,
    4398046511103,
    2199023255551,
    1099511627775,
    549755813887,
    274877906943,
    137438953471,
    68719476735,
    34359738367,
    17179869183,
    8589934591,
    4294967295,
    2147483647,
    1073741823,
    536870911,
    268435455,
    134217727,
    67108863,
    33554431,
    16777215,
    8388607,
    4194303,
    2097151,
    1048575,
    524287,
    262143,
    131071,
    65535,
    32767,
    16383,
    8191,
    4095,
    2047,
    1023,
    511,
    255,
    127,
    63,
    31,
    15,
    7,
    3,
    1,
    0
]
static func rotl64(n : int, r : int) -> int :
    r = r & 63
    if (r == 0) : return n
    return (n << r) | ((n >> (64 - r)) & _rotl64_mask[64 - r])
