from dataclasses import dataclass
from datetime import date, timedelta

from fitpulse.repositories.streaks import StreakRepository


@dataclass(frozen=True)
class StreakTransition:
    action: str
    previous_day: str | None


def decide_streak_transition(current: dict | None, activity_day: date) -> StreakTransition:
    if current is None:
        return StreakTransition("create", None)
    previous_day = date.fromisoformat(current["last_activity_day"])
    if activity_day <= previous_day:
        return StreakTransition("ignore", current["last_activity_day"])
    if activity_day == previous_day + timedelta(days=1):
        return StreakTransition("increment", current["last_activity_day"])
    return StreakTransition("reset", current["last_activity_day"])


class StreakService:
    def __init__(self, repository: StreakRepository) -> None:
        self._repository = repository

    def record_activity_day(self, user_id: str, activity_day: date) -> None:
        for _ in range(3):
            transition = decide_streak_transition(self._repository.get(user_id), activity_day)
            if transition.action == "ignore":
                return
            if transition.action == "create" and self._repository.create(user_id, activity_day):
                return
            if transition.action == "increment" and self._repository.increment(user_id, transition.previous_day or "", activity_day):
                return
            if transition.action == "reset" and self._repository.reset(user_id, transition.previous_day or "", activity_day):
                return
        raise RuntimeError("streak update conflicted repeatedly")

