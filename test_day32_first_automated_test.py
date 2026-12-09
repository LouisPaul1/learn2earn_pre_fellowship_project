#
from day32_first_automated_test import add_minutes

def test_add_minutes_positive_values():
    assert add_minutes(20, 30) == 50


def test_add_minutes_with_zero():
    assert add_minutes(45, 0) == 45