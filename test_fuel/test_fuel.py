from fuel import convert, gauge
import pytest

def test_convert():
    assert convert("1/2") == 50
    assert convert("20/50") == 40
    with pytest.raises(ValueError):
        convert("12/10")
        convert("58/40")
        convert("54.6/100")
        convert("70.5/80")
    with pytest.raises(ZeroDivisionError):
        convert("1/0")
        convert("34/0")


def test_gauge():
    assert gauge(1) == "E"
    assert gauge(0) == "E"
    assert gauge(78) == "78%"
    assert gauge(50) == "50%"
    assert gauge(99) == "F"
    assert gauge(100) == "F"
