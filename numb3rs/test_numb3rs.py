from numb3rs import validate


def test_validate_pattern():
    assert validate("cat") == False
    assert validate("Hello, world") == False
    assert validate("12") == False
    assert validate("5.3.5.6") == True


def test_each():
    assert validate("0.0.0.0") == True
    assert validate("255.255.255.255") == True
    assert validate("255.0.255.0") == True
    assert validate("124.35.2.14") == True
    assert validate("279.52.62.18") == False
    assert validate("79.930.62.18") == False
    assert validate("59.52.405.18") == False
    assert validate("29.52.62.809") == False
