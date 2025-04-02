import pytest

from working import convert


def test_error():
    with pytest.raises(ValueError):
        convert("  ")
        convert("cat")
        convert("12 to 9")
        convert("09:00 AM to 17:00 PM")
        convert("13 AM to 1 PM")
        convert("02:43 AM to 15:53 PM")


def test_full_format():
    assert convert("9:00 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("10:43 AM to 5:00 PM") == "10:43 to 17:00"
    assert convert("9:05 AM to 12:43 PM") == "09:05 to 12:43"
    assert convert("5:45 PM to 8:00 AM") == "17:45 to 08:00"


def test_short_format():
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("10 AM to 4 PM") == "10:00 to 16:00"
    assert convert("12 AM to 8 AM") == "00:00 to 08:00"
    assert convert("9 PM to 5 AM") == "21:00 to 05:00"


def test_combined_full_short():
    assert convert("9:00 AM to 5 PM") == "09:00 to 17:00"
    assert convert("10:45 AM to 7 PM") == "10:45 to 19:00"
    assert convert("1:12 AM to 8 AM") == "01:12 to 08:00"
    assert convert("7:40 PM to 5 AM") == "19:40 to 05:00"


def test_combined_short_full():
    assert convert("9 AM to 2:01 PM") == "09:00 to 14:01"
    assert convert("10 AM to 9:34 PM") == "10:00 to 21:34"
    assert convert("1 AM to 8:12 AM") == "01:00 to 08:12"
    assert convert("7 PM to 2:57 AM") == "19:00 to 02:57"

def test_out_of_range():
    with pytest.raises(ValueError):
        convert("34:00 AM to 82:00 PM")
        convert("23:88 AM to 61:90 PM")
        convert("17:73 AM to 98:60 PM")
        convert("18:72 AM to 26:00 PM")

def test_to():
    with pytest.raises(ValueError):
        convert("9:00 AM 5:00 PM")
        convert("9 AM 5 PM")
        convert("10:45 AM 7 PM")
        convert("7 PM 2:57 AM")
