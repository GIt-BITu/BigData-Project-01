from datetime import datetime, timezone

from fitpulse.services.city_changes import users_with_city_change


def event(user_id: str, hour: int, city: str) -> dict:
    return {"user_id": user_id, "occurred_at": datetime(2026, 12, 1, hour, tzinfo=timezone.utc), "city": {"id": city}}


def test_finds_two_cities_inside_window() -> None:
    events = [event("u1", 8, "oran"), event("u1", 20, "algiers"), event("u2", 8, "oran")]
    assert users_with_city_change(events) == {"u1"}

