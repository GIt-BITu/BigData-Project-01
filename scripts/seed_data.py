from datetime import date, datetime, timezone
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from fitpulse.config import load_settings
from fitpulse.database import create_client, get_database
from fitpulse.models import ActivityInput, UserProfile
from fitpulse.repositories.activities import ActivityRepository
from fitpulse.repositories.streaks import StreakRepository
from fitpulse.repositories.users import UserRepository
from fitpulse.services.activity_ingestion import ActivityIngestionService
from fitpulse.services.streaks import StreakService


def sample_profiles() -> tuple[UserProfile, ...]:
    return (
        UserProfile("u001", "Alia Benali", "Run a 10K", 63.0, {"email": "alia@example.com", "phone": "+213555000001"}),
        UserProfile("u002", "Yacine Merabet", "Improve endurance", 78.5, {"email": "yacine@example.com", "phone": "+213555000002"}),
        UserProfile("u003", "Sara Haddad", "Build strength", 57.2, {"email": "sara@example.com", "phone": "+213555000003"}),
    )


def at(day: str, hour: int) -> datetime:
    return datetime.combine(date.fromisoformat(day), datetime.min.time(), tzinfo=timezone.utc).replace(hour=hour)


def sample_activities() -> tuple[ActivityInput, ...]:
    return (
        ActivityInput("a001", "u001", at("2026-11-28", 7), date(2026, 11, 28), "run", 35, 310, "constantine", "Constantine", "watch", ((6.61, 36.36), (6.62, 36.37)), (122, 138, 151)),
        ActivityInput("a002", "u001", at("2026-11-29", 18), date(2026, 11, 29), "yoga", 40, 140, "constantine", "Constantine", "phone"),
        ActivityInput("a003", "u001", at("2026-11-30", 8), date(2026, 11, 30), "cycle", 50, 410, "algiers", "Algiers", "watch", ((3.05, 36.75), (3.06, 36.76))),
        ActivityInput("a004", "u001", at("2026-12-01", 7), date(2026, 12, 1), "run", 25, 220, "algiers", "Algiers", "watch", heart_rate_bpm=(120, 133, 149)),
        ActivityInput("a005", "u002", at("2026-11-29", 6), date(2026, 11, 29), "walk", 30, 160, "oran", "Oran", "phone"),
        ActivityInput("a006", "u002", at("2026-11-30", 6), date(2026, 11, 30), "strength", 45, 280, "oran", "Oran", "watch", photo_uris=("https://images.example.com/u002/a006-1.jpg",)),
        ActivityInput("a007", "u002", at("2026-12-01", 6), date(2026, 12, 1), "strength", 50, 300, "oran", "Oran", "watch", photo_uris=("https://images.example.com/u002/a007-1.jpg", "https://images.example.com/u002/a007-2.jpg")),
        ActivityInput("a008", "u003", at("2026-11-28", 17), date(2026, 11, 28), "swim", 35, 290, "annaba", "Annaba", "watch", heart_rate_bpm=(118, 129, 141)),
        ActivityInput("a009", "u003", at("2026-11-30", 17), date(2026, 11, 30), "run", 20, 190, "annaba", "Annaba", "phone"),
        ActivityInput("a010", "u003", at("2026-12-01", 18), date(2026, 12, 1), "walk", 25, 130, "constantine", "Constantine", "phone", notes="Recovery session"),
    )


def main() -> None:
    settings = load_settings()
    client = create_client(settings)
    try:
        database = get_database(client, settings)
        users = UserRepository(database.users)
        for profile in sample_profiles():
            users.upsert(profile)
        service = ActivityIngestionService(ActivityRepository(database.activities), StreakService(StreakRepository(database.user_streaks)))
        inserted = sum(service.ingest(activity) for activity in sample_activities())
        print(f"Inserted {inserted} new activities.")
    finally:
        client.close()


if __name__ == "__main__":
    main()

