class_name CSPRNG
var _cipher = CHACHA._ChaChaBlockCipher.new()
var _rounds : int = 20
var _kstate : PackedByteArray = PackedByteArray()
var _cstate : PackedByteArray = PackedByteArray()
"\nConstructor.\n\nParameters\na_rounds:\tNumber of rounds to use in the internal CHACHA cipher used to generate random bits.\n\t\t\tDefault 20. 8 or 12 can be used for increased speed at the expense of some security.\n"
func _init(a_rounds : int = 20) -> void :
    _rounds = a_rounds
    _cstate.resize(16)
    for i in range(16) : _cstate[i] = 0
    var ent : PackedByteArray = PackedByteArray()
    ent.resize(96)
    for i in range(0, ent.size(), 4) :
        var r : int = randi()
        ent[i] = (r >> 24) & 255
        ent[i + 1] = (r >> 16) & 255
        ent[i + 2] = (r >> 8) & 255
        ent[i + 3] = (r) & 255
    add_entropy(ent)
    return
func _inc_cstate() -> void :
    for i in range(0, 16) :
        _cstate[i] = (_cstate[i] + 1) & 255
        if (_cstate[i] != 0) : break
    return
func _gen_block() -> PackedByteArray :
    assert (_kstate.size() > 0)
    var blk : PackedByteArray = _cipher.chacha20_block(_kstate, _cstate, 0, _rounds)
    blk.resize(16)
    for i in range(16) : blk[i] ^= _cstate[i]
    _inc_cstate()
    return blk
"\nAdd entropy to the PRNG.\n\nParameters\na_ent\t:\tEntropy to add.\n"
func add_entropy(a_ent : PackedByteArray) -> void :
    _kstate = SHA256.hash_raw(_kstate + a_ent)
    _inc_cstate()
    return
"\nReturn a buffer filled with cryptographically secure random bytes.\n\nParameters\na_len\t:\tDesired size of buffer. Up to 1Mb.\n\nReturn\t:\tInitialised buffer.\n"
func rand_raw(a_len : int) -> PackedByteArray :
    assert (a_len > 0)
    assert (a_len < 1048576)
    assert (_kstate.size() > 0)
    var op : PackedByteArray = PackedByteArray()
    while (op.size() < a_len) :
        op.append_array(_gen_block())
    _kstate = _gen_block() + _gen_block()
    op.resize(a_len)
    return op
"\nReturn a cryptographically secure random 64 bit integer.\n\nReturn\t:\trandom 64 bit integer.\n"
func rand_64() -> int :
    var rb : PackedByteArray = rand_raw(8)
    var r : int = 0
    for i in range(8) : r = (r << 8) | (rb[i] & 255)
    return r
