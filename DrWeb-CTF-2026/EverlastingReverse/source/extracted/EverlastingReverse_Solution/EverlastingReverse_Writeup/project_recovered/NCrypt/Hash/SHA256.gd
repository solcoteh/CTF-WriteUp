class_name SHA256
"\nHash a buffer using the SHA256 scheme and encode as Base64.\n\nParameters\na_in\t:\tInput buffer.\n\nReturn\t:\tSHA256 of input buffer, encoded as a Base64 string.\n"
static func hash_base64(a_in : PackedByteArray) -> String :
    return Marshalls.raw_to_base64(hash_raw(a_in))
"\nHash a buffer using the SHA256 scheme and encode as hexadecimal.\n\nParameters\na_in\t:\tInput buffer.\n\nReturn\t:\tSHA256 of input buffer, encoded as a hexadecimal string.\n"
static func hash_hex(a_in : PackedByteArray) -> String :
    return NCrypt.raw_to_hex(hash_raw(a_in))
"\nHash a buffer using the SHA256 scheme.\n\nParameters\na_in\t:\tInput buffer.\n\nReturn\t:\tSHA256 of input buffer.\n"
static func hash_raw(a_in : PackedByteArray) -> PackedByteArray :
    var h0 : int = 1779033703
    var h1 : int = 3144134277
    var h2 : int = 1013904242
    var h3 : int = 2773480762
    var h4 : int = 1359893119
    var h5 : int = 2600822924
    var h6 : int = 528734635
    var h7 : int = 1541459225
    var l : int = a_in.size() * 8
    a_in.append(128)
    while ((a_in.size() + 8) & 63 != 0) : a_in.append(0)
    for i in NCrypt.U64_SHIFTS : a_in.append((l >> i) & 255)
    assert (a_in.size() & 63 == 0)
    var w : Array = [
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    ]
    var j : int
    var s0 : int
    var s1 : int
    var t1 : int
    var t2 : int
    var ch : int
    var mj : int
    for pos in range(0, a_in.size(), 64) :
        for i in range(0, 16) :
            j = pos + (i * 4)
            w[i] = (a_in[j] << 24) | (a_in[j + 1] << 16) | (a_in[j + 2] << 8) | a_in[j + 3]
            pass
        for i in range(16, 64) :
            s0 = NCrypt.rotr32(w[i - 15], 7) ^ NCrypt.rotr32(w[i - 15], 18) ^ (w[i - 15] >> 3)
            s1 = NCrypt.rotr32(w[i - 2], 17) ^ NCrypt.rotr32(w[i - 2], 19) ^ (w[i - 2] >> 10)
            w[i] = (w[i - 16] + s0 + w[i - 7] + s1) & NCrypt.B32
            pass
        var a : int = h0
        var b : int = h1
        var c : int = h2
        var d : int = h3
        var e : int = h4
        var f : int = h5
        var g : int = h6
        var h : int = h7
        for i in range(64) :
            s1 = NCrypt.rotr32(e, 6) ^ NCrypt.rotr32(e, 11) ^ NCrypt.rotr32(e, 25)
            ch = (e & f) ^ (( ~e) & g)
            t1 = (h + s1 + ch + _RK[i] + w[i]) & NCrypt.B32
            s0 = NCrypt.rotr32(a, 2) ^ NCrypt.rotr32(a, 13) ^ NCrypt.rotr32(a, 22)
            mj = (a & b) ^ (a & c) ^ (b & c)
            t2 = (s0 + mj) & NCrypt.B32
            h = g
            g = f
            f = e
            e = (d + t1) & NCrypt.B32
            d = c
            c = b
            b = a
            a = (t1 + t2) & NCrypt.B32
            pass
        h0 = (h0 + a) & NCrypt.B32
        h1 = (h1 + b) & NCrypt.B32
        h2 = (h2 + c) & NCrypt.B32
        h3 = (h3 + d) & NCrypt.B32
        h4 = (h4 + e) & NCrypt.B32
        h5 = (h5 + f) & NCrypt.B32
        h6 = (h6 + g) & NCrypt.B32
        h7 = (h7 + h) & NCrypt.B32
        pass
    var digest : PackedByteArray = PackedByteArray()
    digest.resize(32)
    j = 0
    for i in NCrypt.U32_SHIFTS :
        digest[j] = (h0 >> i) & 255
        digest[j + 4] = (h1 >> i) & 255
        digest[j + 8] = (h2 >> i) & 255
        digest[j + 12] = (h3 >> i) & 255
        digest[j + 16] = (h4 >> i) & 255
        digest[j + 20] = (h5 >> i) & 255
        digest[j + 24] = (h6 >> i) & 255
        digest[j + 28] = (h7 >> i) & 255
        j += 1
    return digest
const _RK : Array = [
   1116352408, 1899447441, 3049323471, 3921009573, 961987163, 1508970993, 2453635748, 2870763221,
   3624381080, 310598401, 607225278, 1426881987, 1925078388, 2162078206, 2614888103, 3248222580,
   3835390401, 4022224774, 264347078, 604807628, 770255983, 1249150122, 1555081692, 1996064986,
   2554220882, 2821834349, 2952996808, 3210313671, 3336571891, 3584528711, 113926993, 338241895,
   666307205, 773529912, 1294757372, 1396182291, 1695183700, 1986661051, 2177026350, 2456956037,
   2730485921, 2820302411, 3259730800, 3345764771, 3516065817, 3600352804, 4094571909, 275423344,
   430227734, 506948616, 659060556, 883997877, 958139571, 1322822218, 1537002063, 1747873779,
   1955562222, 2024104815, 2227730452, 2361852424, 2428436474, 2756734187, 3204031479, 3329325298
]
