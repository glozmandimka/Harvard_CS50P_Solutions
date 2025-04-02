from jar import Jar
import pytest


def test_init():
    with pytest.raises(ValueError):
        Jar(-1)
        Jar(10, 11)


def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"


def test_deposit():
    jar = Jar(10, 4)
    with pytest.raises(ValueError):
        jar.deposit(7)


def test_withdraw():
    jar = Jar(10, 5)
    with pytest.raises(ValueError):
        jar.deposit(6)
