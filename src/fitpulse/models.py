from dataclasses import dataclass
from datetime import date, datetime
from typing import Any
from urllib.parse import urlparse


def _require_text(value: str, field_name: str) -> None:
    if not value.strip():
        raise ValueError(f"{field_name} must not be empty")


def _require_uri(uri: str) -> None:
    parsed = urlparse(uri)
    if parsed.scheme not in {"https", "http", "s3"} or not parsed.netloc:
        raise ValueError("photo URIs must use http, https, or s3")


@dataclass(frozen=True)
class UserProfile:
    user_id: str
    name: str
    fitness_goal: str
    weight_kg: float
    contact: dict[str, str]
    timezone: str = "UTC"

    def __post_init__(self) -> None:
        _require_text(self.user_id, "user_id")
        _require_text(self.name, "name")
        _require_text(self.fitness_goal, "fitness_goal")
        if self.weight_kg <= 0:
            raise ValueError("weight_kg must be positive")

    def as_document(self) -> dict[str, Any]:
        return {
            "user_id": self.user_id,
            "name": self.name,
            "fitness_goal": self.fitness_goal,
            "weight_kg": self.weight_kg,
            "contact": self.contact,
            "timezone": self.timezone,
        }


@dataclass(frozen=True)
class ActivityInput:
    activity_id: str
    user_id: str
    occurred_at: datetime
    activity_day: date
    workout_type: str
    duration_minutes: int
    calories_burned: float
    city_id: str
    city_name: str
    device_type: str
    gps_route: tuple[tuple[float, float], ...] = ()
    heart_rate_bpm: tuple[int, ...] = ()
    photo_uris: tuple[str, ...] = ()
    notes: str | None = None

    def __post_init__(self) -> None:
        for value, field_name in (
            (self.activity_id, "activity_id"),
            (self.user_id, "user_id"),
            (self.workout_type, "workout_type"),
            (self.city_id, "city_id"),
            (self.city_name, "city_name"),
            (self.device_type, "device_type"),
        ):
            _require_text(value, field_name)
        if self.occurred_at.tzinfo is None:
            raise ValueError("occurred_at must include a timezone")
        if self.duration_minutes <= 0 or self.calories_burned < 0:
            raise ValueError("duration and calories must be non-negative")
        for uri in self.photo_uris:
            _require_uri(uri)

    def as_document(self) -> dict[str, Any]:
        document = {
            "activity_id": self.activity_id,
            "user_id": self.user_id,
            "occurred_at": self.occurred_at,
            "activity_day": self.activity_day.isoformat(),
            "workout_type": self.workout_type,
            "duration_minutes": self.duration_minutes,
            "calories_burned": self.calories_burned,
            "city": {"id": self.city_id, "name": self.city_name},
            "device": {"type": self.device_type},
            "schema_version": 1,
        }
        if self.gps_route:
            document["gps_route"] = {"type": "LineString", "coordinates": list(self.gps_route)}
        if self.heart_rate_bpm:
            document["heart_rate_bpm"] = list(self.heart_rate_bpm)
        if self.photo_uris:
            document["photo_uris"] = list(self.photo_uris)
        if self.notes:
            document["notes"] = self.notes
        return document

