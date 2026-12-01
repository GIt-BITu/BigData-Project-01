from datetime import date
from typing import Any

from pymongo import DESCENDING
from pymongo.collection import Collection


class StreakRepository:
    def __init__(self, collection: Collection) -> None:
        self._collection = collection

    def get(self, user_id: str) -> dict[str, Any] | None:
        return self._collection.find_one({"user_id": user_id}, {"_id": 0})

    def create(self, user_id: str, activity_day: date) -> bool:
        result = self._collection.update_one(
            {"user_id": user_id},
            {"$setOnInsert": {"user_id": user_id, "last_activity_day": activity_day.isoformat(), "streak_days": 1}},
            upsert=True,
        )
        return result.upserted_id is not None

    def increment(self, user_id: str, previous_day: str, activity_day: date) -> bool:
        result = self._collection.update_one(
            {"user_id": user_id, "last_activity_day": previous_day},
            {"$set": {"last_activity_day": activity_day.isoformat()}, "$inc": {"streak_days": 1}},
        )
        return result.modified_count == 1

    def reset(self, user_id: str, previous_day: str, activity_day: date) -> bool:
        result = self._collection.update_one(
            {"user_id": user_id, "last_activity_day": previous_day},
            {"$set": {"last_activity_day": activity_day.isoformat(), "streak_days": 1}},
        )
        return result.modified_count == 1

    def leaderboard(self, limit: int = 20) -> list[dict[str, Any]]:
        return list(self._collection.find({}, {"_id": 0}).sort("streak_days", DESCENDING).limit(limit))

