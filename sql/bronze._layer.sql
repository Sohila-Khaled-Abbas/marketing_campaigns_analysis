-- Create schema for pipeline
CREATE SCHEMA IF NOT EXISTS marketing_bronze;

-- Create table to store raw marketing data
CREATE TABLE IF NOT EXISTS marketing_bronze.raw_marketing_campaign (
    campaign_id BIGINT PRIMARY KEY,
    company TEXT,
    campaign_type TEXT,
    target_audience TEXT,
    duration_text TEXT,
    channel_used TEXT,
    conversion_rate NUMERIC(5,4),
    acquisition_cost NUMERIC(12,2),
    roi NUMERIC(8,4),
    location TEXT,
    language TEXT,
    clicks BIGINT,
    impressions BIGINT,
    engagement_score BIGINT,
    customer_segment TEXT,
    campaign_date DATE,
    ingestion_timestamp TIMESTAMP DEFAULT NOW()
);
