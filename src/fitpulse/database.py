from pymongo import MongoClient
from pymongo.database import Database

from fitpulse.config import Settings


def create_client(settings: Settings) -> MongoClient:
    client = MongoClient(settings.mongo_uri, serverSelectionTimeoutMS=5000)
    client.admin.command("ping")
    return client


def get_database(client: MongoClient, settings: Settings) -> Database:
    return client[settings.database_name]

