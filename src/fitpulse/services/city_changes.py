from datetime import datetime, timedelta
from itertools import groupby
from typing import Any, Iterable


def _has_city_change_within(events: list[dict[str, Any]], window: timedelta) -> bool:
    for position, earlier in enumerate(events):
        for later in events[position + 1:]:
            if later["occurred_at"] - earlier["occurred_at"] > window:
                break
            if later["city"]["id"] != earlier["city"]["id"]:
                return True
    return False


def users_with_city_change(events: Iterable[dict[str, Any]], hours: int = 24) -> set[str]:
    matched_users: set[str] = set()
    for user_id, timeline in groupby(events, key=lambda item: item["user_id"]):
        if _has_city_change_within(list(timeline), timedelta(hours=hours)):
            matched_users.add(user_id)
    return matched_users

