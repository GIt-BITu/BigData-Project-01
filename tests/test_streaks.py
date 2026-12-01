from datetime import date

from fitpulse.services.streaks import decide_streak_transition


def test_first_activity_creates_streak() -> None:
    assert decide_streak_transition(None, date(2026, 12, 1)).action == "create"


def test_next_day_increments_streak() -> None:
    current = {"last_activity_day": "2026-12-01", "streak_days": 1}
    assert decide_streak_transition(current, date(2026, 12, 2)).action == "increment"


def test_gap_resets_streak() -> None:
    current = {"last_activity_day": "2026-12-01", "streak_days": 4}
    assert decide_streak_transition(current, date(2026, 12, 3)).action == "reset"

