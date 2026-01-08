-- Silver view: cleaned & transformed marketing campaigns
CREATE OR REPLACE VIEW marketing_silver.v_campaign_cleaned AS
SELECT
    campaign_id,
    company,
    campaign_type,
    target_audience,
    
    -- Duration in days: extract numeric value; convert weeks to days if mentioned
    CASE
        WHEN duration_text ~* 'week' THEN (regexp_replace(duration_text,'[^0-9]','')::int * 7)
        WHEN duration_text ~* 'day' THEN regexp_replace(duration_text,'[^0-9]','')::int
        WHEN duration_text ~ '^[0-9]+$' THEN duration_text::int
        ELSE NULL
    END AS duration_days,
    
    LOWER(channel_used) AS channel_used_clean,
    
    conversion_rate,
    
    -- Acquisition cost: remove non-numeric chars, convert to numeric
    CASE
        WHEN acquisition_cost ~ '[0-9.]+' THEN regexp_replace(acquisition_cost,'[^0-9.]','')::numeric
        ELSE NULL
    END AS acquisition_cost_clean,
    
    roi,
    location,
    UPPER(language) AS language,
    clicks,
    impressions,
    engagement_score,
    customer_segment,
    campaign_date,
    NOW() AS transformation_timestamp
FROM marketing_bronze.raw_marketing_campaign;
