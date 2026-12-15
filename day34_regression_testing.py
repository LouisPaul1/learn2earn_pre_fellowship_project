import pytest

from day33_boundary_and_invalid_cases import target_achieved
from day33_boundary_and_invalid_cases import validate_name
from day33_boundary_and_invalid_cases import check_duplicate_id

# Regression testing for the study tracking system
'''
Worked example
A learner name containing only spaces was wrongly accepted. Create a test asserting that ' ' is rejected after strip. Fix the validation, rerun the test, and also check that 'Ada' is still accepted. Keep both tests.

Practise
Choose one real bug you fixed, reproduce it with a test, repair it and rerun all existing tests.

from my day33_boundary and invalid cases module, my target_achieved() function does not reject negative study minutes. It simply returns False when the target is positive. If negative minutes are invalid input, that should be a separate validation rule.
'''

'''def test_negative_minutes_regression():
    # Negative study minutes should be rejected
    try:
        target_achieved(-40, 60)
        assert False, "Negative minutes should raise ValueError"
    except ValueError:
        assert True
'''

def test_negative_minutes_regression():
    # Negative study minutes should be rejected
    with pytest.raises(ValueError):
        target_achieved(-40, 60)
