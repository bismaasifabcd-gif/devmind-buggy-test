from utils import add_item, is_even


def test_add_item():
    assert add_item("a") == ["a"]


def test_is_even():
    assert is_even(4)
    assert not is_even(3)
