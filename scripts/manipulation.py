"""Build Gold-layer campaign, segment, and channel aggregates."""

from __future__ import annotations

import os

import pandas as pd
from sqlalchemy import URL, create_engine, text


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


def main() -> None:
    engine = build_engine()
    try:
        df = pd.read_sql_query(
            "SELECT * FROM marketing_silver.v_campaign_cleaned", engine
        )
        if df.empty:
            raise ValueError("The Silver view contains no campaign rows.")

        # Undefined ratios stay null rather than being divided by a fake 1.
        conversion_denominator = df["conversion_rate"].where(
            df["conversion_rate"].ne(0)
        )
        impression_denominator = df["impressions"].where(
            df["impressions"].ne(0)
        )
        df["cac"] = df["acquisition_cost_clean"].div(conversion_denominator)
        df["engagement_ratio"] = df["clicks"].div(impression_denominator)

        # Preserve the source ROI scale; do not silently multiply it by 100.
        segment_agg = (
            df.groupby("customer_segment", dropna=False)
            .agg(
                campaigns=("campaign_id", "nunique"),
                avg_conversion_rate=("conversion_rate", "mean"),
                avg_cac=("cac", "mean"),
                avg_roi=("roi", "mean"),
                avg_engagement_ratio=("engagement_ratio", "mean"),
                total_clicks=("clicks", "sum"),
                total_impressions=("impressions", "sum"),
            )
            .reset_index()
        )

        campaign_agg = (
            df.groupby("campaign_id", dropna=False)
            .agg(
                company=("company", "first"),
                campaign_type=("campaign_type", "first"),
                channel=("channel_used_clean", "first"),
                target_audience=("target_audience", "first"),
                conversion_rate=("conversion_rate", "mean"),
                cac=("cac", "mean"),
                roi=("roi", "mean"),
                engagement_ratio=("engagement_ratio", "mean"),
                clicks=("clicks", "sum"),
                impressions=("impressions", "sum"),
            )
            .reset_index()
        )

        channel_agg = (
            df.groupby("channel_used_clean", dropna=False)
            .agg(
                campaigns=("campaign_id", "nunique"),
                avg_conversion_rate=("conversion_rate", "mean"),
                avg_cac=("cac", "mean"),
                avg_roi=("roi", "mean"),
                total_clicks=("clicks", "sum"),
                total_impressions=("impressions", "sum"),
            )
            .reset_index()
        )

        with engine.begin() as connection:
            connection.execute(text("CREATE SCHEMA IF NOT EXISTS marketing_gold"))
            segment_agg.to_sql(
                "gold_segment_agg",
                connection,
                schema="marketing_gold",
                if_exists="replace",
                index=False,
            )
            campaign_agg.to_sql(
                "gold_campaign_agg",
                connection,
                schema="marketing_gold",
                if_exists="replace",
                index=False,
            )
            channel_agg.to_sql(
                "gold_channel_agg",
                connection,
                schema="marketing_gold",
                if_exists="replace",
                index=False,
            )

        print(
            "Created Gold aggregates: gold_segment_agg, "
            "gold_campaign_agg, and gold_channel_agg."
        )
    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
