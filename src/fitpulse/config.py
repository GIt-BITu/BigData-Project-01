from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    mongo_uri: str
    database_name: str
    spark_master: str


def load_settings() -> Settings:
    return Settings(
        mongo_uri=os.getenv("MONGODB_URI", "mongodb://localhost:27017/?directConnection=true"),
        database_name=os.getenv("MONGODB_DATABASE", "fitpulse"),
        spark_master=os.getenv("SPARK_MASTER", "local[*]"),
    )

