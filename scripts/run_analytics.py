from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from fitpulse.analytics.daily_calories import run_daily_calorie_job
from fitpulse.config import load_settings


def main() -> None:
    count = run_daily_calorie_job(load_settings())
    print(f"Updated {count} daily calorie reports.")


if __name__ == "__main__":
    main()

