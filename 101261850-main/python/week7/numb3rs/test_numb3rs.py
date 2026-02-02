# test_numb3rs.py

from numb3rs import validate

def test_valid_addresses():
    # Some common valid addresses
    assert validate("0.0.0.0") == True
    assert validate("255.255.255.255") == True
    assert validate("192.168.1.1") == True
    assert validate("10.0.0.1") == True
    assert validate("127.0.0.1") == True

def test_out_of_range():
    # Numbers out of range
    assert validate("256.100.50.25") == False
    assert validate("192.168.1.300") == False
    assert validate("999.999.999.999") == False

def test_wrong_format():
    # Wrong number of parts
    assert validate("192.168.1") == False
    assert validate("192.168.1.1.1") == False
    # Missing parts
    assert validate("192..1.1") == False

def test_non_numeric():
    # Non-numeric parts
    assert validate("abc.def.ghi.jkl") == False
    assert validate("192.168.one.1") == False
    assert validate("192.168.1.a") == False

def test_extra_whitespace():
    # Should fail if extra spaces
    assert validate(" 192.168.1.1") == False
    assert validate("192.168.1.1 ") == False
