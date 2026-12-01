from pyspark.sql import DataFrame, SparkSession, functions as F

from fitpulse.config import Settings
from fitpulse.database import create_client, get_database
from fitpulse.repositories.activities import ActivityRepository
from fitpulse.repositories.reports import DailyReportRepository


def create_spark_session(settings: Settings) -> SparkSession:
    session = (
        SparkSession.builder.appName("fitpulse-daily-calories")
        .master(settings.spark_master)
        .config("spark.sql.warehouse.dir", "/tmp/fitpulse-spark-warehouse")
        .config("spark.ui.showConsoleProgress", "false")
        .getOrCreate()
    )
    session.sparkContext.setLogLevel("ERROR")
    return session


def create_activity_frame(spark: SparkSession, rows: list[dict]) -> DataFrame | None:
    if not rows:
        return None
    return spark.createDataFrame(rows)


def aggregate_daily_calories(activity_frame: DataFrame) -> DataFrame:
    return activity_frame.groupBy("user_id", "activity_day").agg(F.sum("calories_burned").alias("calories_burned"))


def persist_reports(report_frame: DataFrame, reports: DailyReportRepository) -> int:
    rows = report_frame.collect()
    for row in rows:
        reports.upsert(row["user_id"], row["activity_day"], float(row["calories_burned"]))
    return len(rows)


def run_daily_calorie_job(settings: Settings) -> int:
    client = create_client(settings)
    spark = create_spark_session(settings)
    try:
        database = get_database(client, settings)
        rows = ActivityRepository(database.activities).calorie_rows()
        activity_frame = create_activity_frame(spark, rows)
        if activity_frame is None:
            return 0
        reports = DailyReportRepository(database.daily_user_calories)
        return persist_reports(aggregate_daily_calories(activity_frame), reports)
    finally:
        spark.stop()
        client.close()

