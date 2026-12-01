from collections.abc import Iterable
from typing import Any


def activity_summary(rows: Iterable[dict[str, Any]], user_id: str) -> dict[str, int]:
    user_rows = [row for row in rows if row["user_id"] == user_id]
    return {
        "activities": len(user_rows),
        "calories": int(sum(row["calories_burned"] for row in user_rows)),
        "cities": len({row["city"]["id"] for row in user_rows}),
    }


def user_streak(rows: Iterable[dict[str, Any]], user_id: str) -> int:
    return next((row["streak_days"] for row in rows if row["user_id"] == user_id), 0)

