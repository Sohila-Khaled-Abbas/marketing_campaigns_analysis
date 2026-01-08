# -------------------------
# Gold Layer: Advanced Metrics and KPIs
# -------------------------

# import necessary libraries
import pandas as pd
from sqlalchemy import create_engine
# PostgreSQL connection
engine = create_engine(
    "postgresql+psycopg2://postgres:203010@localhost:5432/marketing_compagins"
)
# Load Silver view
df = pd.read_sql("SELECT * FROM marketing_silver.v_campaign_cleaned", engine)

# Display basic info and first few rows
df.info()
df.head()
# -------------------------
# Derived Metrics
# -------------------------

# Customer Acquisition Cost (CAC) per campaign
df['cac'] = df['acquisition_cost_clean'] / df['conversion_rate'].replace(0, 1)

# ROI % already available; optional: normalize
df['roi_percent'] = df['roi'] * 100

# Engagement ratio: clicks / impressions
df['engagement_ratio'] = df['clicks'] / df['impressions'].replace(0, 1)

# Display updated dataframe with new metrics
df.head()
# -------------------------
# Segment-level Aggregations
# -------------------------
segment_agg = (
    df.groupby('customer_segment')
    .agg(
        campaigns=('campaign_id', 'nunique'),
        avg_conversion_rate=('conversion_rate', 'mean'),
        avg_cac=('cac', 'mean'),
        avg_roi=('roi_percent', 'mean'),
        avg_engagement_ratio=('engagement_ratio', 'mean'),
        total_clicks=('clicks', 'sum'),
        total_impressions=('impressions', 'sum')
    )
    .reset_index()
)

# Display segment-level aggregations
segment_agg.head()
# -------------------------
# Campaign-level KPIs
# -------------------------
campaign_agg = (
    df.groupby('campaign_id')
    .agg(
        company=('company', 'first'),
        campaign_type=('campaign_type', 'first'),
        channel=('channel_used_clean', 'first'),
        target_audience=('target_audience', 'first'),
        conversion_rate=('conversion_rate', 'mean'),
        cac=('cac', 'mean'),
        roi_percent=('roi_percent', 'mean'),
        engagement_ratio=('engagement_ratio', 'mean'),
        clicks=('clicks', 'sum'),
        impressions=('impressions', 'sum')
    )
    .reset_index()
)

# Display campaign-level KPIs
campaign_agg.head()
# -------------------------
# Channel-level KPIs
# -------------------------
channel_agg = (
    df.groupby('channel_used_clean')
    .agg(
        campaigns=('campaign_id', 'nunique'),
        avg_conversion_rate=('conversion_rate', 'mean'),
        avg_cac=('cac', 'mean'),
        avg_roi=('roi_percent', 'mean'),
        total_clicks=('clicks', 'sum'),
        total_impressions=('impressions', 'sum')
    )
    .reset_index()
)

# Display channel-level KPIs
channel_agg.head()
from sqlalchemy import text

# -------------------------
# Save Gold layer tables
# -------------------------
# Create the schema if it doesn't exist
with engine.connect() as conn:
	conn.execute(text("CREATE SCHEMA IF NOT EXISTS marketing_gold;"))
	conn.commit()

segment_agg.to_sql('gold_segment_agg', engine, schema='marketing_gold', if_exists='replace', index=False)
campaign_agg.to_sql('gold_campaign_agg', engine, schema='marketing_gold', if_exists='replace', index=False)
channel_agg.to_sql('gold_channel_agg', engine, schema='marketing_gold', if_exists='replace', index=False)

print("Gold layer tables created: segment_agg, campaign_agg, channel_agg")