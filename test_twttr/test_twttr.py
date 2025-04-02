import pytest
from twttr import shorten


def test_shorten():
    assert shorten("hello, world") == "hll, wrld"
    assert shorten("") == ""
    assert shorten("0324324324") == "0324324324"
    assert shorten("hEllO wOrlD") == "hll wrlD"
