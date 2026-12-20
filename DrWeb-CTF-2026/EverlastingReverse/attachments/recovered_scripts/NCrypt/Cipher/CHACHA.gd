class_name CHACHA extends NCrypt
"\nEncrypt a buffer using the CHACHA scheme and encode as Base64.\n\nThe counter value is treated as either a 32 or 64 bit big endian integer\ndepending on if the initialisation vector is 96 or 64 bits respectively.\n\nReference CHACHA specifies 8/12/20 rounds and a 64 bit initialisation vector.\nRFC7539 CHACHA specifies 20 rounds and a 96 bit initialisation vector.\n\nParameters\na_in\t:\tInput buffer.\na_ky\t:\t128/256 bit encryption key.\na_iv\t:\t64/96 bit initialisation vector.\na_ctr\t:\tInitial block counter.\na_rounds:\tNumber of CHACHA rounds 8/12/20\n\nReturn\t:\tEncrypted buffer, same length as input buffer, encoded as a Base64 string.\n"
static func encrypt_base64(a_in : PackedByteArray, a_ky : PackedByteArray, a_iv : PackedByteArray, a_ctr : int = 1, a_rounds : int = 20) -> String :
    return Marshalls.raw_to_base64(encrypt_raw(a_in, a_ky, a_iv, a_ctr, a_rounds))
"\nEncrypt a buffer using the CHACHA scheme and encode as hexadecimal.\n\nThe counter value is treated as either a 32 or 64 bit big endian integer\ndepending on if the initialisation vector is 96 or 64 bits respectively.\n\nReference CHACHA specifies 8/12/20 rounds and a 64 bit initialisation vector.\nRFC7539 CHACHA specifies 20 rounds and a 96 bit initialisation vector.\n\nParameters\na_in\t:\tInput buffer.\na_ky\t:\t128/256 bit encryption key.\na_iv\t:\t64/96 bit initialisation vector.\na_ctr\t:\tInitial block counter.\na_rounds:\tNumber of CHACHA rounds 8/12/20\n\nReturn\t:\tEncrypted buffer, same length as input buffer, encoded as a hexadecimal string.\n"
static func encrypt_hex(a_in : PackedByteArray, a_ky : PackedByteArray, a_iv : PackedByteArray, a_ctr : int = 1, a_rounds : int = 20) -> String :
    return NCrypt.raw_to_hex(encrypt_raw(a_in, a_ky, a_iv, a_ctr, a_rounds))
"\nEncrypt a buffer using the CHACHA scheme.\n\nThe counter value is treated as either a 32 or 64 bit big endian integer\ndepending on if the initialisation vector is 96 or 64 bits respectively.\n\nReference CHACHA specifies 8/12/20 rounds and a 64 bit initialisation vector.\nRFC7539 CHACHA specifies 20 rounds and a 96 bit initialisation vector.\n\nParameters\na_in\t:\tInput buffer.\na_ky\t:\t128/256 bit encryption key.\na_iv\t:\t64/96 bit initialisation vector.\na_ctr\t:\tInitial block counter.\na_rounds:\tNumber of CHACHA rounds 8/12/20\n\nReturn\t:\tEncrypted buffer, same length as input buffer.\n"
static func encrypt_raw(a_in : PackedByteArray, a_ky : PackedByteArray, a_iv : PackedByteArray, a_ctr : int = 1, a_rounds : int = 20) -> PackedByteArray :
    assert (a_ky.size() == 16 || a_ky.size() == 32)
    assert (a_iv.size() == 8 || a_iv.size() == 12)
    assert (a_iv.size() == 8 || (a_iv.size() == 12 && a_ctr < 4294967296))
    assert (a_rounds == 8 || a_rounds == 12 || a_rounds == 20)
    var op : PackedByteArray = PackedByteArray()
    op.resize(a_in.size())
    var key : PackedByteArray = PackedByteArray()
    var chacha : _ChaChaBlockCipher = _ChaChaBlockCipher.new()
    var i : int = 0
    var ki : int = 64
    var ctr : int = a_ctr
    while (i < a_in.size()) :
        if (ki == 64) :
            key = chacha.chacha20_block(a_ky, a_iv, ctr, a_rounds)
            ki = 0
            ctr += 1
        op[i] = a_in[i] ^ key[ki]
        i += 1
        ki += 1
    return op
"\nDecrypt a Base64 encoded buffer using the CHACHA scheme.\n\nParameters\na_in\t:\tBase64 encoded encrypted buffer.\na_ky\t:\t128/256 bit encryption key.\na_iv\t:\t64/96 bit initialisation vector.\na_ctr\t:\tInitial block counter.\na_rounds:\tNumber of CHACHA rounds 8/12/20\n\nReturn\t:\tDecrypted buffer.\n"
static func decrypt_base64(a_in : String, a_ky : PackedByteArray, a_iv : PackedByteArray, a_ctr : int = 1, a_rounds : int = 20) -> PackedByteArray :
    return decrypt_raw(Marshalls.base64_to_raw(a_in), a_ky, a_iv, a_ctr, a_rounds)
"\nDecrypt a hexadecimal encoded buffer using the CHACHA scheme.\n\nParameters\na_in\t:\tHexadecimal encoded encrypted buffer.\na_ky\t:\t128/256 bit encryption key.\na_iv\t:\t64/96 bit initialisation vector.\na_ctr\t:\tInitial block counter.\na_rounds:\tNumber of CHACHA rounds 8/12/20\n\nReturn\t:\tDecrypted buffer.\n"
static func decrypt_hex(a_in : String, a_ky : PackedByteArray, a_iv : PackedByteArray, a_ctr : int = 1, a_rounds : int = 20) -> PackedByteArray :
    return encrypt_raw(NCrypt.hex_to_raw(a_in), a_ky, a_iv, a_ctr, a_rounds)
"\nDecrypt a buffer using the CHACHA scheme.\n\nParameters\na_in\t:\tEncrypted buffer.\na_ky\t:\t128/256 bit encryption key.\na_iv\t:\t64/96 bit initialisation vector.\na_ctr\t:\tInitial block counter.\na_rounds:\tNumber of CHACHA rounds 8/12/20\n\nReturn\t:\tDecrypted buffer.\n"
static func decrypt_raw(a_in : PackedByteArray, a_ky : PackedByteArray, a_iv : PackedByteArray, a_ctr : int = 1, a_rounds : int = 20) -> PackedByteArray :
    return encrypt_raw(a_in, a_ky, a_iv, a_ctr, a_rounds)
class _ChaChaBlockCipher :
    var st : Array = []
    var ws : Array = []
    var ky : PackedByteArray = PackedByteArray()
    func _init() -> void :
        st.resize(16)
        ws.resize(16)
        for i in range(16) :
            st[i] = 0
            ws[i] = 0
        ky.resize(64)
        return
    func chacha20_block(a_ky : PackedByteArray, a_iv : PackedByteArray, a_ctr : int, a_rounds : int) -> PackedByteArray :
        assert (st.size() == 16)
        assert (ws.size() == 16)
        assert (a_ky.size() == 16 || a_ky.size() == 32)
        assert (a_iv.size() == 8 || a_iv.size() == 12 || a_iv.size() == 16)
        var s : int = 4
        if (a_ky.size() == 16) :
            st[0] = 1634760805
            st[1] = 824206446
            st[2] = 2036477238
            st[3] = 1797285236
            for i in range(0, 16, 4) :
                st[s] = _u8_to_u32le(a_ky[i], a_ky[i + 1], a_ky[i + 2], a_ky[i + 3])
                st[s + 4] = st[s]
                s += 1
        else :
            st[0] = 1634760805
            st[1] = 857760878
            st[2] = 2036477234
            st[3] = 1797285236
            for i in range(0, 32, 4) :
                st[s] = _u8_to_u32le(a_ky[i], a_ky[i + 1], a_ky[i + 2], a_ky[i + 3])
                s += 1
        if (a_iv.size() == 8) :
            st[12] = (a_ctr >> 32) & NCrypt.B32
            st[13] = (a_ctr) & NCrypt.B32
            s = 14
            for i in range(0, 8, 4) :
                st[s] = _u8_to_u32le(a_iv[i], a_iv[i + 1], a_iv[i + 2], a_iv[i + 3])
                s += 1
        elif(a_iv.size() == 12) :
            st[12] = a_ctr & NCrypt.B32
            s = 13
            for i in range(0, 12, 4) :
                st[s] = _u8_to_u32le(a_iv[i], a_iv[i + 1], a_iv[i + 2], a_iv[i + 3])
                s += 1
        else :
            s = 12
            for i in range(0, 16, 4) :
                st[s] = _u8_to_u32le(a_iv[i], a_iv[i + 1], a_iv[i + 2], a_iv[i + 3])
                s += 1
        for i in range(ws.size()) :
            ws[i] = st[i]
        for r in range(a_rounds >> 1) :
            _qround(ws, 0, 4, 8, 12)
            _qround(ws, 1, 5, 9, 13)
            _qround(ws, 2, 6, 10, 14)
            _qround(ws, 3, 7, 11, 15)
            _qround(ws, 0, 5, 10, 15)
            _qround(ws, 1, 6, 11, 12)
            _qround(ws, 2, 7, 8, 13)
            _qround(ws, 3, 4, 9, 14)
        var ki : int = 0
        for i in range(st.size()) :
            st[i] = (st[i] + ws[i]) & NCrypt.B32
            ky[ki] = ((st[i]) & 255)
            ky[ki + 1] = ((st[i] >> 8) & 255)
            ky[ki + 2] = ((st[i] >> 16) & 255)
            ky[ki + 3] = ((st[i] >> 24) & 255)
            ki += 4
        return ky
    func _qround(st : Array, a : int, b : int, c : int, d : int) -> void :
        st[a] = (st[a] + st[b]) & NCrypt.B32; st[d] ^= st[a]; st[d] = NCrypt.rotl32(st[d], 16)
        st[c] = (st[c] + st[d]) & NCrypt.B32; st[b] ^= st[c]; st[b] = NCrypt.rotl32(st[b], 12)
        st[a] = (st[a] + st[b]) & NCrypt.B32; st[d] ^= st[a]; st[d] = NCrypt.rotl32(st[d], 8)
        st[c] = (st[c] + st[d]) & NCrypt.B32; st[b] ^= st[c]; st[b] = NCrypt.rotl32(st[b], 7)
        return
    func _u8_to_u32le(a : int, b : int, c : int, d : int) -> int :
        return ((a & 255) | ((b & 255) << 8) | ((c & 255) << 16) | ((d & 255) << 24)) & NCrypt.B32
