class_name ARCFOUR
"\nEncrypt a buffer using the ARCFOUR scheme and encode as Base64.\n\nParameters\na_in\t:\tInput buffer.\na_ky\t:\t1-256 byte encryption key.\na_drop\t:\tNumber of initial keystream bytes to drop (optional, default 0).\n\nReturn\t:\tEncrypted buffer, same length as input buffer, encoded as a Base64 string.\n"
static func encrypt_base64(a_in : PackedByteArray, a_ky : PackedByteArray, a_drop : int = 0) -> String :
    return Marshalls.raw_to_base64(encrypt_raw(a_in, a_ky, a_drop))
"\nEncrypt a buffer using the ARCFOUR scheme and encode as hexadecimal.\n\nParameters\na_in\t:\tInput buffer.\na_ky\t:\t1-256 byte encryption key.\na_drop\t:\tNumber of initial keystream bytes to drop (optional, default 0).\n\nReturn\t:\tEncrypted buffer, same length as input buffer, encoded as a hexadecimal string.\n"
static func encrypt_hex(a_in : PackedByteArray, a_ky : PackedByteArray, a_drop : int = 0) -> String :
    return NCrypt.raw_to_hex(encrypt_raw(a_in, a_ky, a_drop))
"\nEncrypt a buffer using the ARCFOUR scheme.\n\nParameters\na_in\t:\tInput buffer.\na_ky\t:\t1-256 byte encryption key.\na_drop\t:\tNumber of initial keystream bytes to drop (optional, default 0).\n\nReturn\t:\tEncrypted buffer, same length as input buffer.\n"
static func encrypt_raw(a_in : PackedByteArray, a_ky : PackedByteArray, a_drop : int = 0) -> PackedByteArray :
    var il : int = a_in.size()
    var kl : int = a_ky.size()
    assert (il >= 1)
    assert (kl >= 1)
    assert (kl <= 256)
    var op : PackedByteArray = PackedByteArray()
    op.resize(il)
    var j : int = 0
    var k : int = 0
    var t : int = 0
    var s : PackedByteArray = PackedByteArray()
    s.resize(256)
    for i in range(256) :
        s[i] = i
    for i in range(256) :
        j = (j + s[i] + a_ky[i % kl]) & 255
        t = s[i]
        s[i] = s[j]
        s[j] = t
    var i = 0
    j = 0
    k = 0
    for p in range(il + a_drop) :
        i = (i + 1) & 255
        j = (j + s[i]) & 255
        t = s[i]
        s[i] = s[j]
        s[j] = t
        if (p >= a_drop) :
            op[k] = a_in[k] ^ s[(s[i] + s[j]) & 255]
            k += 1
    return op
"\nDecrypt a Base64 encoded buffer using the ARCFOUR scheme.\n\nParameters\na_in\t:\tBase64 encoded encrypted buffer.\na_ky\t:\t1-256 byte encryption key.\na_drop\t:\tNumber of initial keystream bytes to drop (optional, default 0).\n\nReturn\t:\tDecrypted buffer.\n"
static func decrypt_base64(a_in : String, a_ky : PackedByteArray, a_drop : int = 0) -> PackedByteArray :
    return decrypt_raw(Marshalls.base64_to_raw(a_in), a_ky, a_drop)
"\nDecrypt a hexadecimal encoded buffer using the ARCFOUR scheme.\n\nParameters\na_in\t:\tHexadecimal encoded encrypted buffer.\na_ky\t:\t1-256 byte encryption key.\na_drop\t:\tNumber of initial keystream bytes to drop (optional, default 0).\n\nReturn\t:\tDecrypted buffer.\n"
static func decrypt_hex(a_in : String, a_ky : PackedByteArray, a_drop : int = 0) -> PackedByteArray :
    return encrypt_raw(NCrypt.hex_to_raw(a_in), a_ky, a_drop)
"\nDecrypt a buffer using the ARCFOUR scheme.\n\nParameters\na_in\t:\tEncrypted buffer.\na_ky\t:\t1-256 byte encryption key.\na_drop\t:\tNumber of initial keystream bytes to drop (optional, default 0).\n\nReturn\t:\tDecrypted buffer.\n"
static func decrypt_raw(a_in : PackedByteArray, a_ky : PackedByteArray, a_drop : int = 0) -> PackedByteArray :
    return encrypt_raw(a_in, a_ky, a_drop)
