import pytest
from seasons import get_date
import datetime


def test_get():
    assert get_date("1999-11-12") == datetime.date(1999, 11, 12)
    assert get_date("1967-09-17") == datetime.date(1967, 9, 17)
    assert get_date("1480-05-12") == datetime.date(1480, 5, 12)
    with pytest.raises(SystemExit):
        get_date("2001-13-04")
        get_date("1973-10-34")
        get_date("1973-13-32")
        get_date(" - - ")
        get_date("cat-dog-cat")
