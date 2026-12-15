'''In Python, assert is a built-in keyword used to check if a condition is True.

If the condition is True, Python does nothing and moves on to the next line.

If the condition is False, Python stops immediately and raises an AssertionError.

Think of it as a automated sanity check: "I claim this must be true right here—if it isn't, stop and alert me."'''
from day32_first_automated_test import add_minutes

def test_add_minutes_positive_values():
    assert add_minutes(20, 30) == 50


def test_add_minutes_with_zero():
    assert add_minutes(45, 0) == 45

    