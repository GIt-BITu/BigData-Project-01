from typing import Any

from pymongo.collection import Collection

from fitpulse.models import UserProfile


class UserRepository:
    def __init__(self, collection: Collection) -> None:
        self._collection = collection

    def upsert(self, profile: UserProfile) -> None:
        self._collection.update_one({"user_id": profile.user_id}, {"$set": profile.as_document()}, upsert=True)

    def update_profile(self, user_id: str, changes: dict[str, Any]) -> None:
        self._collection.update_one({"user_id": user_id}, {"$set": changes})

    def list_users(self) -> list[dict[str, Any]]:
        return list(self._collection.find({}, {"_id": 0}).sort("user_id", 1))

