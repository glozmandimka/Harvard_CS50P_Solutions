from plates import is_valid


def test_len():
    assert is_valid(" ") == False
    assert is_valid("CSAAA44") == False
    assert is_valid("AAA222") == True
    assert is_valid("1") == False


def test_first_al():
    assert is_valid("A8") == False
    assert is_valid("CS555") == True
    assert is_valid("C55S") == False
    assert is_valid("22CS") == False


def test_digit():
    assert is_valid("CS05") == False
    assert is_valid("CS4A") == False
    assert is_valid("CS444") == True
    assert is_valid("CS4A3") == False


def test_symbol():
    assert is_valid("CSAA4") == True
    assert is_valid("CS AA4") == False
    assert is_valid("CSA,A4") == False
    assert is_valid("CSA.A4") == False
