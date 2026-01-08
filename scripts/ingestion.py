# Script to ingest marketing campaign data into PostgreSQL

# Imports
import pandas as pd
from sqlalchemy import create_engine
# PostgreSQL connection
engine = create_engine(
    "postgresql+psycopg2://postgres:203010@localhost:5432/marketing_compagins"
)

# Load CSV
df = pd.read_csv("D:/courses/Data Science/Projects/Excel/marketing_analysis/data/raw/marketing_campaign_dataset.csv")

# Rename date column for consistency
df.rename(columns={'Date':'campaign_date', 'Duration':'duration_text'}, inplace=True)

# Convert types
df['conversion_rate'] = pd.to_numeric(df['Conversion_Rate'], errors='coerce')
df['acquisition_cost'] = pd.to_numeric(df['Acquisition_Cost'], errors='coerce')
df['roi'] = pd.to_numeric(df['ROI'], errors='coerce')
df['clicks'] = pd.to_numeric(df['Clicks'], errors='coerce')
df['impressions'] = pd.to_numeric(df['Impressions'], errors='coerce')
df['engagement_score'] = pd.to_numeric(df['Engagement_Score'], errors='coerce')
df['campaign_date'] = pd.to_datetime(df['campaign_date'], errors='coerce')

# Lowercase column names
df.columns = [c.lower() for c in df.columns]

# Remove duplicate columns to avoid SQL errors
df = df.loc[:, ~df.columns.duplicated()]

# Ingest data into PostgreSQL
df.to_sql(
    'raw_marketing_campaign',
    engine,
    schema='marketing_bronze',
    if_exists='replace',  # overwrite instead of append
    index=False
)