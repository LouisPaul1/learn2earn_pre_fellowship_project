import pytest
import main


@pytest.fixture(autouse=True)
def reset_project_data(monkeypatch, tmp_path):
    """Give each test fresh in-memory lists and temporary JSON file paths."""
    monkeypatch.setattr(main, "learners", [])
    monkeypatch.setattr(main, "goals", [])
    monkeypatch.setattr(main, "sessions", [])
    monkeypatch.setattr(main, "LEARNERS_FILE", str(tmp_path / "learners.json"))
    monkeypatch.setattr(main, "GOALS_FILE", str(tmp_path / "goals.json"))
    monkeypatch.setattr(main, "SESSIONS_FILE", str(tmp_path / "sessions.json"))


def test_add_learner_success():
    assert main.add_learner("L01", "Ada") == "Learner added successfully."
    assert main.learners == [{"id": "L01", "name": "Ada"}]


def test_blank_name_is_rejected():
    assert main.add_learner("L01", "   ") == "Error: Learner name cannot be blank."
    assert main.learners == []


def test_duplicate_id_is_rejected():
    main.add_learner("L01", "Ada")
    result = main.add_learner("L01", "Ben")
    assert result == "Error: Learner ID already exists."
    assert len(main.learners) == 1


def test_goal_must_be_positive_integer():
    main.add_learner("L01", "Ada")
    assert main.set_goal("L01", 0) == "Error: Target must be a positive integer."
    assert main.set_goal("L01", -10) == "Error: Target must be a positive integer."


def test_goal_for_unknown_learner_is_rejected():
    assert main.set_goal("L99", 100) == "Error: Learner ID not found."


def test_session_with_negative_minutes_is_rejected():
    main.add_learner("L01", "Ada")
    result = main.record_session("L01", "Python", "2026-12-14", -10)
    assert result == "Validation failed: minutes must be a non-negative integer."
    assert main.sessions == []


def test_session_with_invalid_date_is_rejected():
    main.add_learner("L01", "Ada")
    result = main.record_session("L01", "Python", "2026-02-30", 20)
    assert result == "Validation failed: date must use YYYY-MM-DD format."
    assert main.sessions == []


def test_valid_sessions_total_and_progress():
    main.add_learner("L01", "Ada")
    main.record_session("L01", "Python", "2026-12-14", 20)
    main.record_session("L01", "Functions", "2026-12-14", 40)
    assert main.calculate_total_minutes("L01") == 60
    assert main.calculate_progress(main.sessions, 100) == (60, 60.0)


def test_zero_target_progress_returns_message():
    result = main.calculate_progress([], 0)
    assert result == "Invalid target: target must be a positive integer."


def test_goal_is_updated_not_duplicated():
    main.add_learner("L01", "Ada")
    main.set_goal("L01", 100)
    main.set_goal("L01", 150)
    assert len(main.goals) == 1
    assert main.goals[0]["target"] == 150


def test_session_data_is_saved_as_json_list(tmp_path):
    main.add_learner("L01", "Ada")
    main.record_session("L01", "Python", "2026-12-14", 30)
    loaded = main.load_data(main.SESSIONS_FILE)
    assert loaded == [{
        "learner_id": "L01",
        "topic": "Python",
        "date": "2026-12-14",
        "minutes": 30
    }]

