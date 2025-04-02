from bank import value


def test_value_1():
    assert value("Hello, how are you") == 0
    assert value("hello, nice to meet you, how are you?") == 0
    assert value("hello, yes, you are right") == 0


def test_value_2():
    assert value("hey") == 20
    assert value("How is it???") == 20
    assert value("hall, how big it is") == 20


def test_value_3():
    assert value("Where can I pay the fine?") == 100
    assert value("I am so happy") == 100
    assert value("What is my pension?") == 100
