"""Load the source marketing campaign CSV into the Bronze table."""

from __future__ import annotations

import argparse
import os
from pathlib import Path

import pandas as pd
from sqlalchemy import URL, create_engine, text

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = ROOT / "data" / "raw" / "marketing_campaign_dataset.csv"
TARGET_COLUMNS = [
    "campaign_id",
    "company",
    "campaign_type",
    "target_audience",
    "duration_text",
    "channel_used",
    "conversion_rate",
    "acquisition_cost",
    "roi",
    "location",
    "language",
    "clicks",
    "impressions",
    "engagement_score",
    "customer_segment",
    "campaign_date",
]


def build_engine():
    required = ("POSTGRES_USER", "POSTGRES_PASSWORD", "POSTGRES_DB")
    missing = [key for key in required if not os.getenv(key)]
    if missing:
        raise RuntimeError(
            "Set POSTGRES_USER, POSTGRES_PASSWORD, and POSTGRES_DB. "
            "POSTGRES_HOST and POSTGRES_PORT are optional."
        )

    url = URL.create(
        "postgresql+psycopg2",
        username=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        host=os.getenv("POSTGRES_HOST", "localhost"),
        port=int(os.getenv("POSTGRES_PORT", "5432")),
        database=os.environ["POSTGRES_DB"],
    )
    return create_engine(url, pool_pre_ping=True)


def prepare_data(input_path: Path) -> pd.DataFrame:
    if not input_path.is_file():
        raise FileNotFoundError(f"Source dataset not found: {input_path}")

    frame = pd.read_csv(input_path)
    frame.columns = [column.strip().lower() for column in frame.columns]
    frame = frame.rename(
        columns={"date": "campaign_date", "duration": "duration_text"}
    )

    missing = set(TARGET_COLUMNS).difference(frame.columns)
    if missing:
        raise ValueError(
            "Source dataset is missing expected fields: "
            + ", ".join(sorted(missing))
        )

    for column in (
        "campaign_id",
        "conversion_rate",
        "acquisition_cost",
        "roi",
        "clicks",
        "impressions",
        "engagement_score",
    ):
        cleaned = (
            frame[column]
            .astype("string")
            .str.replace(r"[$,]", "", regex=True)
            .str.strip()
        )
        frame[column] = pd.to_numeric(cleaned, errors="coerce")

    frame["campaign_date"] = pd.to_datetime(
        frame["campaign_date"], errors="coerce"
    ).dt.date

    if frame["campaign_id"].isna().any():
        raise ValueError("campaign_id contains missing or non-numeric values.")
    if frame["campaign_id"].duplicated().any():
        raise ValueError("campaign_id must be unique in the source dataset.")

    return frame[TARGET_COLUMNS].copy()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    args = parser.parse_args()

    frame = prepare_data(args.input)
    engine = build_engine()
    try:
        with engine.begin() as connection:
            # Preserve the SQL-defined table, types, and primary-key constraint.
            connection.execute(
                text("TRUNCATE TABLE marketing_bronze.raw_marketing_campaign")
            )
            frame.to_sql(
                "raw_marketing_campaign",
                connection,
                schema="marketing_bronze",
                if_exists="append",
                index=False,
            )
        print(f"Loaded {len(frame):,} campaign rows into the Bronze table.")
    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
