# Worked example
# Suppose a total function follows the rule 'ignore negative values'. Inputs [10, 20] should produce 30, [] should produce 0, and [-3, 15] should produce 15. Write the expected answers before running the function. If the actual result differs, that is a reproducible bug.

# Practise
# Write five test cases for calculate_total including normal numbers, an empty list and a negative number under your chosen rule.


"""Calculate study totals while ignoring negative values."""


def calculate_total(study_minutes):
    """Return the sum of non-negative study durations."""
    total_minutes = 0

    for minutes in study_minutes:
        if minutes >= 0:
            total_minutes += minutes

    return total_minutes


def run_tests():
    """Check expected results against actual results."""
    test_cases = [
        ([10, 20], 30),
        ([], 0),
        ([-3, 15], 15),
        ([0, 5], 5),
        ([-5, -2], 0)
    ]

    for test_number, (test_input, expected_result) in enumerate(
        test_cases, start=1
    ):
        actual_result = calculate_total(test_input)

        if actual_result == expected_result:
            status = "PASS"
        else:
            status = "FAIL"

        print(f"Test {test_number}: {status}")
        print(f"Input: {test_input}")
        print(f"Expected: {expected_result}")
        print(f"Actual: {actual_result}")
        print("-" * 30)


if __name__ == "__main__":
    run_tests()
    
