class_name SIPHASH
"\nHash a buffer using the SIPHASH scheme and encode as Base64.\n\nThe default is to calculate a 64-bit SipHash-2-4 hash.\n\nParameters\na_in\t\t:\tInput buffer.\na_ky\t\t:\t128 bits hash key.\na_crounds\t:\tSipHash C parameter. Default 2.\na_drounds\t:\tSipHash D parameter. Default 4.\na_outlen\t:\tOutput hash length in bytes. Must be 8 or 16 (64 or 128 bits).\n\nReturn\t\t:\tSipHash of input buffer, encoded as a Base64 string.\n"
static func hash_base64(a_in : PackedByteArray, a_ky : PackedByteArray, a_crounds : int = 2, a_drounds : int = 4, a_outlen : int = 8) -> String :
    return Marshalls.raw_to_base64(hash_raw(a_in, a_ky, a_crounds, a_drounds, a_outlen))
"\nHash a buffer using the SIPHASH scheme and encode as hexadecimal.\n\nThe default is to calculate a 64-bit SipHash-2-4 hash.\n\nParameters\na_in\t\t:\tInput buffer.\na_ky\t\t:\t128 bits hash key.\na_crounds\t:\tSipHash C parameter. Default 2.\na_drounds\t:\tSipHash D parameter. Default 4.\na_outlen\t:\tOutput hash length in bytes. Must be 8 or 16 (64 or 128 bits).\n\nReturn\t\t:\tSipHash of input buffer, encoded as a hexadecimal string.\n"
static func hash_hex(a_in : PackedByteArray, a_ky : PackedByteArray, a_crounds : int = 2, a_drounds : int = 4, a_outlen : int = 8) -> String :
    return NCrypt.raw_to_hex(hash_raw(a_in, a_ky, a_crounds, a_drounds, a_outlen))
"\nHash a buffer using the SIPHASH scheme.\n\nThe default is to calculate a 64-bit SipHash-2-4 hash.\n\nParameters\na_in\t\t:\tInput buffer.\na_ky\t\t:\t128 bits hash key.\na_crounds\t:\tSipHash C parameter. Default 2.\na_drounds\t:\tSipHash D parameter. Default 4.\na_outlen\t:\tOutput hash length in bytes. Must be 8 or 16 (64 or 128 bits).\n\nReturn\t\t:\tSipHash of input buffer.\n"
static func hash_raw(a_in : PackedByteArray, a_ky : PackedByteArray, a_crounds : int = 2, a_drounds : int = 4, a_outlen : int = 8) -> PackedByteArray :
    assert (a_ky.size() == 16)
    assert (a_outlen == 8 || a_outlen == 16)
    var v0 : int = 8317987319222330741;
    var v1 : int = 7237128888997146477;
    var v2 : int = 7816392313619706465;
    var v3 : int = 8387220255154660723;
    var k0 : int = 0
    var k1 : int = 0
    for i in range(8) :
        k0 = (k0 << 8) | a_ky[7 - i]
        k1 = (k1 << 8) | a_ky[7 - i + 8]
    v3 ^= k1
    v2 ^= k0
    v1 ^= k1
    v0 ^= k0
    if (a_outlen == 16) : v1 ^= 238
    var ilen : int = a_in.size()
    var imax : int = ilen - (ilen % 8)
    var ilft : int = ilen & 7
    var m : int
    for i in range(0, imax, 8) :
        m = _u8_to_u64le(a_in[i], a_in[i + 1], a_in[i + 2], a_in[i + 3], a_in[i + 4], a_in[i + 5], a_in[i + 6], a_in[i + 7]);
        v3 ^= m;
        for j in range(a_crounds) :
            v0 += v1
            v1 = NCrypt.rotl64(v1, 13)
            v1 ^= v0
            v0 = NCrypt.rotl64(v0, 32)
            v2 += v3
            v3 = NCrypt.rotl64(v3, 16)
            v3 ^= v2
            v0 += v3
            v3 = NCrypt.rotl64(v3, 21)
            v3 ^= v0
            v2 += v1
            v1 = NCrypt.rotl64(v1, 17)
            v1 ^= v2
            v2 = NCrypt.rotl64(v2, 32)
        v0 ^= m;
    var b : int = 0
    for i in range(ilft, 0, -1) :
        b = (b << 8) | (a_in[imax + i - 1] & 255)
    b |= (ilen & 255) << 56
    v3 ^= b
    for j in range(a_crounds) :
        v0 += v1
        v1 = NCrypt.rotl64(v1, 13)
        v1 ^= v0
        v0 = NCrypt.rotl64(v0, 32)
        v2 += v3
        v3 = NCrypt.rotl64(v3, 16)
        v3 ^= v2
        v0 += v3
        v3 = NCrypt.rotl64(v3, 21)
        v3 ^= v0
        v2 += v1
        v1 = NCrypt.rotl64(v1, 17)
        v1 ^= v2
        v2 = NCrypt.rotl64(v2, 32)
    v0 ^= b
    if (a_outlen == 16) : v2 ^= 238
    else : v2 ^= 255
    for j in range(a_drounds) :
        v0 += v1
        v1 = NCrypt.rotl64(v1, 13)
        v1 ^= v0
        v0 = NCrypt.rotl64(v0, 32)
        v2 += v3
        v3 = NCrypt.rotl64(v3, 16)
        v3 ^= v2
        v0 += v3
        v3 = NCrypt.rotl64(v3, 21)
        v3 ^= v0
        v2 += v1
        v1 = NCrypt.rotl64(v1, 17)
        v1 ^= v2
        v2 = NCrypt.rotl64(v2, 32)
    b = v0 ^ v1 ^ v2 ^ v3
    var op : PackedByteArray = PackedByteArray()
    for i in NCrypt.U64_SHIFTS_INV :
        op.append((b >> i) & 255)
    if (a_outlen == 16) :
        v1 ^= 221
        for j in range(a_drounds) :
            v0 += v1
            v1 = NCrypt.rotl64(v1, 13)
            v1 ^= v0
            v0 = NCrypt.rotl64(v0, 32)
            v2 += v3
            v3 = NCrypt.rotl64(v3, 16)
            v3 ^= v2
            v0 += v3
            v3 = NCrypt.rotl64(v3, 21)
            v3 ^= v0
            v2 += v1
            v1 = NCrypt.rotl64(v1, 17)
            v1 ^= v2
            v2 = NCrypt.rotl64(v2, 32)
        b = v0 ^ v1 ^ v2 ^ v3
        for i in NCrypt.U64_SHIFTS_INV :
            op.append((b >> i) & 255)
    assert (op.size() == a_outlen)
    return op
static func _u8_to_u64le(a : int, b : int, c : int, d : int, e : int, f : int, g : int, h : int) -> int :
        return ((a & 255) | ((b & 255) << 8) | ((c & 255) << 16) | ((d & 255) << 24) | ((e & 255) << 32) | ((f & 255) << 40) | ((g & 255) << 48) | ((h & 255) << 56))
