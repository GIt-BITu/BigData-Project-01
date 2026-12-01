from pymongo import ASCENDING, DESCENDING, IndexModel
from pymongo.database import Database


def create_indexes(database: Database) -> None:
    database.users.create_indexes([IndexModel("user_id", unique=True)])
    database.activities.create_indexes(
        [
            IndexModel("activity_id", unique=True),
            IndexModel([("user_id", ASCENDING), ("occurred_at", DESCENDING)]),
            IndexModel([("user_id", ASCENDING), ("occurred_at", ASCENDING), ("city.id", ASCENDING)]),
            IndexModel([("activity_day", ASCENDING), ("user_id", ASCENDING)]),
            IndexModel([("gps_route", "2dsphere")]),
        ]
    )
    database.daily_user_calories.create_indexes(
        [IndexModel([("user_id", ASCENDING), ("activity_day", ASCENDING)], unique=True)]
    )
    database.user_streaks.create_indexes([IndexModel("user_id", unique=True)])

