from xor_cipher_core import (
    cyclic_xor,
    cyclic_xor_in_place,
    xor,
    xor_in_place,
)


def test_xor():
    result = xor(b"Hello, world!", 0x42)
    assert result == b"\n'..-nb5-0.&c"


def test_cyclic_xor():
    result = cyclic_xor(b"Hello, world!", b"BLOB")
    assert result == b"\n)#.-`o5->#&c"


def test_xor_in_place():
    data = bytearray(b"Hello, world!")
    xor_in_place(data, 0x42)
    assert bytes(data) == b"\n'..-nb5-0.&c"


def test_cyclic_xor_in_place():
    data = bytearray(b"Hello, world!")
    cyclic_xor_in_place(data, b"BLOB")
    assert bytes(data) == b"\n)#.-`o5->#&c"
