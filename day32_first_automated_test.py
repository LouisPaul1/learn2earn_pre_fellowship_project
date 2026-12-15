# Worked example
# Define def add(a, b): return a + b. A pytest test named test_add_positive_numbers can assert add(2, 3) == 5. Change the expected result to 6 and observe the test fail. Put the correct result back and rerun.

# Practise
# Create two basic pytest tests for a pure Python function. Run them and see what passing and failing output look like.

def add_minutes(base_minutes: int, extra_minutes: int) -> int:
    """Return total study minutes from two integer amounts."""
    return base_minutes + extra_minutes
