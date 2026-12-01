from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from fitpulse.config import load_settings
from fitpulse.database import create_client, get_database
from fitpulse.indexes import create_indexes


def main() -> None:
    settings = load_settings()
    client = create_client(settings)
    try:
        create_indexes(get_database(client, settings))
    finally:
        client.close()


if __name__ == "__main__":
    main()

