from um import count


def test_count():
    assert count(" ") == 0
    assert count("Hello, um! Yes I am angry") == 1
    assert count("Um um um um ...") == 4


def test_inword():
    assert count("Umm.., hello") == 0
    assert count("Umm umm") == 0
    assert count("umm umm um umy") == 1


def test_case():
    assert count("UM Hello, ?UM!") == 2
    assert count("UMM Umm uM UM") == 2
