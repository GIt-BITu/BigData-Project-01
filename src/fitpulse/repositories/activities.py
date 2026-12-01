from typing import Any

from pymongo import ASCENDING, DESCENDING
from pymongo.collection import Collection
from pymongo.errors import DuplicateKeyError


class ActivityRepository:
    def __init__(self, collection: Collection) -> None:
        self._collection = collection

    def insert(self, document: dict[str, Any]) -> bool:
        try:
            self._collection.insert_one(document)
        except DuplicateKeyError:
            return False
        return True

    def recent_for_user(self, user_id: str, limit: int = 20) -> list[dict[str, Any]]:
        projection = {"_id": 0, "activity_id": 1, "occurred_at": 1, "workout_type": 1, "duration_minutes": 1, "calories_burned": 1, "city": 1}
        return list(self._collection.find({"user_id": user_id}, projection).sort("occurred_at", DESCENDING).limit(limit))

    def schema_samples_for_user(self, user_id: str, limit: int = 20) -> list[dict[str, Any]]:
        projection = {"_id": 0, "activity_id": 1, "workout_type": 1, "duration_minutes": 1, "gps_route": 1, "heart_rate_bpm": 1, "photo_uris": 1}
        return list(self._collection.find({"user_id": user_id}, projection).sort("occurred_at", DESCENDING).limit(limit))

    def city_timeline(self) -> list[dict[str, Any]]:
        projection = {"_id": 0, "user_id": 1, "occurred_at": 1, "city.id": 1}
        return list(self._collection.find({}, projection).sort([("user_id", ASCENDING), ("occurred_at", ASCENDING)]))

    def calorie_rows(self) -> list[dict[str, Any]]:
        projection = {"_id": 0, "user_id": 1, "activity_day": 1, "calories_burned": 1}
        return list(self._collection.find({}, projection))

    def list_user_ids(self) -> list[str]:
        return sorted(self._collection.distinct("user_id"))

    def all_summaries(self) -> list[dict[str, Any]]:
        projection = {"_id": 0, "user_id": 1, "calories_burned": 1, "city.id": 1}
        return list(self._collection.find({}, projection))

