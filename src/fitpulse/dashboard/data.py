from pymongo.database import Database

from fitpulse.repositories.activities import ActivityRepository
from fitpulse.repositories.reports import DailyReportRepository
from fitpulse.repositories.streaks import StreakRepository


def activity_repository(database: Database) -> ActivityRepository:
    return ActivityRepository(database.activities)


def report_repository(database: Database) -> DailyReportRepository:
    return DailyReportRepository(database.daily_user_calories)


def streak_repository(database: Database) -> StreakRepository:
    return StreakRepository(database.user_streaks)

