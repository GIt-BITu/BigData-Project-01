from datetime import date, datetime, timezone

import pytest

from fitpulse.models import ActivityInput


def build_activity(**changes):
    values = {
        "activity_id": "a1",
        "user_id": "u1",
        "occurred_at": datetime(2026, 12, 1, tzinfo=timezone.utc),
        "activity_day": date(2026, 12, 1),
        "workout_type": "run",
        "duration_minutes": 30,
        "calories_burned": 250,
        "city_id": "constantine",
        "city_name": "Constantine",
        "device_type": "watch",
    }
    values.update(changes)
    return ActivityInput(**values)


def test_activity_omits_optional_fields() -> None:
    document = build_activity().as_document()
    assert "gps_route" not in document
    assert "photo_uris" not in document


def test_activity_rejects_invalid_photo_uri() -> None:
    with pytest.raises(ValueError):
        build_activity(photo_uris=("photo.jpg",))

