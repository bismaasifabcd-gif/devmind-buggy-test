from calculator import apply_discount, average


def test_average():
    assert average([2, 4, 6]) == 4


def test_average_empty():
    assert average([]) == 0


def test_discount():
    assert apply_discount(200, 10) == 180
