import pytest
# Worked example
# If a goal requires 60 minutes, test 59, 60 and 61. The result for exactly 60 must be consistent with your 'target achieved' rule. Also test negative minutes and an empty learner name. State what should happen before writing code.
# Practise
# Add tests for a target of zero, an empty name and a duplicate learner ID. Decide what valid behaviour means first.

def target_achieved(study_minutes, target_minutes):
    """Check whether the study target has been reached."""

    if study_minutes < 0 or target_minutes < 0:
        raise ValueError("Minutes cannot be negative")

    return study_minutes >= target_minutes


def validate_name(learner_name):
    """Reject an empty learner name."""
    return learner_name.strip() != ""


def check_duplicate_id(learner_id, existing_ids):
    """Check whether a learner ID already exists."""
    return learner_id in existing_ids


