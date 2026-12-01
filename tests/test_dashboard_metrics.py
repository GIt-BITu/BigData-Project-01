from fitpulse.dashboard.metrics import activity_summary, user_streak


def test_activity_summary_is_limited_to_selected_user() -> None:
    rows = [
        {"user_id": "u1", "calories_burned": 120, "city": {"id": "oran"}},
        {"user_id": "u1", "calories_burned": 80, "city": {"id": "algiers"}},
        {"user_id": "u2", "calories_burned": 300, "city": {"id": "oran"}},
    ]
    assert activity_summary(rows, "u1") == {"activities": 2, "calories": 200, "cities": 2}


def test_user_streak_defaults_to_zero() -> None:
    assert user_streak([], "u1") == 0

