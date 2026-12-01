from fitpulse.models import ActivityInput
from fitpulse.repositories.activities import ActivityRepository
from fitpulse.services.streaks import StreakService


class ActivityIngestionService:
    def __init__(self, activities: ActivityRepository, streaks: StreakService) -> None:
        self._activities = activities
        self._streaks = streaks

    def ingest(self, activity: ActivityInput) -> bool:
        inserted = self._activities.insert(activity.as_document())
        if inserted:
            self._streaks.record_activity_day(activity.user_id, activity.activity_day)
        return inserted

