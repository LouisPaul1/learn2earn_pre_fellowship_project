# Test cases for boundary and invalid scenarios
'''In Python, assert is a built-in keyword used to check if a condition is True.

If the condition is True, Python does nothing and moves on to the next line.

If the condition is False, Python stops immediately and raises an AssertionError.

Think of it as a automated sanity check: "I claim this must be true right here—if it isn't, stop and alert me."'''

import pytest

from day33_boundary_and_invalid_cases import target_achieved
from day33_boundary_and_invalid_cases import validate_name
from day33_boundary_and_invalid_cases import check_duplicate_id

def test_target_achieved():
    assert target_achieved(60, 60) == True
    assert target_achieved(59, 60) == False
    assert target_achieved(61, 60) == True
    assert target_achieved(0, 0) == True


def test_negative_minutes_regression():
    with pytest.raises(ValueError):
        target_achieved(-40, 60)
def test_validate_name():
    assert validate_name("Alice") == True
    assert validate_name("") == False
    assert validate_name("   ") == False

def test_check_duplicate_id():
    assert check_duplicate_id("123", ["123", "456"]) == True
    assert check_duplicate_id("789", ["123", "456"]) == False

    