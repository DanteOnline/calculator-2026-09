from calculator.sum import sum


def test_sum():
    assert sum(1, 3) == 4

def test_other_sum():
    assert sum(4, 7) == 11