from typing import Any

from pymongo import DESCENDING
from pymongo.collection import Collection


class DailyReportRepository:
    def __init__(self, collection: Collection) -> None:
        self._collection = collection

    def upsert(self, user_id: str, activity_day: str, calories_burned: float) -> None:
        self._collection.update_one(
            {"user_id": user_id, "activity_day": activity_day},
            {"$set": {"calories_burned": calories_burned}},
            upsert=True,
        )

    def list_reports(self) -> list[dict[str, Any]]:
        return list(self._collection.find({}, {"_id": 0}).sort([("activity_day", DESCENDING), ("user_id", 1)]))

