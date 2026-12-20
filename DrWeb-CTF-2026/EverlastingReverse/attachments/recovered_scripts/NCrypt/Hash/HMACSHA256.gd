class_name HMACSHA256
"\nCompute the MAC of a buffer using the HMAC-SHA256 scheme and encode as Base64.\n\nParameters\na_in\t:\tInput buffer.\na_ky\t:\tHMAC key.\n\nReturn\t:\tHMAC-SHA256 of input buffer, encoded as a Base64 string.\n"
static func hmac_base64(a_in : PackedByteArray, a_ky : PackedByteArray) -> String :
    return Marshalls.raw_to_base64(hmac_raw(a_in, a_ky))
"\nCompute the MAC of a buffer using the HMAC-SHA256 scheme and encode as hexadecimal.\n\nParameters\na_in\t:\tInput buffer.\na_ky\t:\tHMAC key.\n\nReturn\t:\tHMAC-SHA256 of input buffer, encoded as a hexadecimal string.\n"
static func hmac_hex(a_in : PackedByteArray, a_ky : PackedByteArray) -> String :
    return NCrypt.raw_to_hex(hmac_raw(a_in, a_ky))
"\nCompute the MAC of a buffer using the HMAC-SHA256 scheme.\n\nParameters\na_in\t:\tInput buffer.\na_ky\t:\tHMAC key.\n\nReturn\t:\tHMAC-SHA256 of input buffer.\n"
static func hmac_raw(a_in : PackedByteArray, a_ky : PackedByteArray) -> PackedByteArray :
    if (a_ky.size() > 64) :
        a_ky = SHA256.hash_raw(a_ky)
    while (a_ky.size() < 64) :
        a_ky.append(0)
    assert (a_ky.size() == 64)
    var outer : PackedByteArray = PackedByteArray()
    var inner : PackedByteArray = PackedByteArray()
    for i in range(a_ky.size()) :
        outer.append(a_ky[i] ^ 92)
        inner.append(a_ky[i] ^ 54)
    return SHA256.hash_raw(outer + SHA256.hash_raw(inner + a_in))
