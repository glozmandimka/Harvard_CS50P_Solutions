import pytest
from project import *


def test_get_user():
    with pytest.raises(ValueError):
        # Login check
        User("user", "1234567D", "100")
        User("user_name_is_user", "1234567D", "100")
        User("user@gmail.com_user", "1234567D", "100")
        User("@gmail.com_user_user", "1234567D", "100")
        # Password check
        User("user@gmail.com", "1234", "100")
        User("user@gmail.com", "1234567f", "100")
        User("user@gmail.com", "lolololol", "100")
        # Balance check
        User("user@gmail.com", "1234567K", "one")
        User("user@gmail.com", "1234567K", "-10")


def test_contour():
    assert contour("All right") == f"\n{"=" * 9}\nAll right\n{"=" * 9}\n"
    assert contour("You have successfully registered") == (
        f"\n{"=" * 32}\nYou have successfully registered\n{"=" * 32}\n")


def test_start_menu():
    assert start_menu() == """+----------+----------------+
| Option   | Action         |
+==========+================+
| 1        | Registration   |
+----------+----------------+
| 2        | Authentication |
+----------+----------------+
| 3        | Finish program |
+----------+----------------+"""


def test_show_balance():
    user = User("user@gmail.com", "1234567D", "1000")
    assert show_balance(user) == """+-------------------+
| Current balance   |
+===================+
| 1000$             |
+-------------------+"""
