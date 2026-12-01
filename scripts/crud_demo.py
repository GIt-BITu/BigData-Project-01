from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from fitpulse.config import load_settings
from fitpulse.database import create_client, get_database
from fitpulse.repositories.activities import ActivityRepository
from fitpulse.repositories.reports import DailyReportRepository
from fitpulse.repositories.streaks import StreakRepository
from fitpulse.repositories.users import UserRepository
from fitpulse.services.city_changes import users_with_city_change


def main() -> None:
    settings = load_settings()
    client = create_client(settings)
    try:
        database = get_database(client, settings)
        users = UserRepository(database.users)
        users.update_profile("u001", {"fitness_goal": "Complete a half marathon", "weight_kg": 62.5, "contact.email": "alia.fit@example.com"})
        activities = ActivityRepository(database.activities)
        print("Q2", activities.recent_for_user("u001"))
        print("Q4", sorted(users_with_city_change(activities.city_timeline())))
        print("Q5", DailyReportRepository(database.daily_user_calories).list_reports())
        print("Q6", StreakRepository(database.user_streaks).leaderboard())
    finally:
        client.close()


if __name__ == "__main__":
    main()

