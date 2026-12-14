<div align="center">

# Marketing Campaign Analytics — Learning & ETL Project

**A guided marketing-analytics case study with AI mentoring materials, Python preparation, and a PostgreSQL Bronze–Silver–Gold workflow.**

![Python](https://img.shields.io/badge/Python-Analytics-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Data%20Pipeline-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![License](https://img.shields.io/github/license/Sohila-Khaled-Abbas/marketing_campaigns_analysis?style=for-the-badge)

</div>

---

## Project overview

This repository combines two related learning assets:

1. A structured mentoring package for working through a marketing-campaign analytics case study, from business questions and data profiling to analysis, reporting, and interpretation.
2. A starter analytics pipeline that loads campaign records into PostgreSQL, exposes a cleaned Silver view, and creates Gold-level aggregates for campaign, channel, and customer-segment analysis.

The Waffarha framing in some of the learning notes is an illustrative case-study context. This repository does not claim to be an official company engagement or a verified production marketing dashboard.

## What is included

| Area | Files | Purpose |
| --- | --- | --- |
| Mentoring framework | docs/marketing_analysis_mentoring_prompt.md | Main guided analysis prompt |
| Implementation guide | docs/prompt_implementation_guide.md | Phase-by-phase execution guide |
| Quick start | docs/quick_start_guide.md | How to work through the materials |
| Examples | docs/example_interactions_guide.md | Sample interactions and review patterns |
| Data exploration | notebooks/ | Bronze ingestion and Gold analysis notebooks |
| Python pipeline | scripts/ | PostgreSQL ingestion and Gold aggregations |
| SQL layers | sql/ | Bronze table and Silver view definitions |
| Data | data/raw/ and data/processed/ | Source and prepared campaign datasets |
| Reporting assets | reports/ and images/ | Supporting report assets and visuals |

## Analytics workflow

    Campaign dataset
          ↓
    Bronze — raw campaign records
          ↓
    Silver — normalized fields and cleaned dimensions
          ↓
    Gold — campaign, channel, and segment aggregates
          ↓
    Analysis, dashboard design, and business interpretation

## Run the PostgreSQL workflow

### 1. Create a database and configure credentials

Create a PostgreSQL database, then set the following environment variables in the shell where you will run the scripts:

**Windows PowerShell**

    $env:POSTGRES_HOST = "localhost"
    $env:POSTGRES_PORT = "5432"
    $env:POSTGRES_DB = "your_database_name"
    $env:POSTGRES_USER = "your_database_user"
    $env:POSTGRES_PASSWORD = "your_database_password"

**macOS / Linux**

    export POSTGRES_HOST="localhost"
    export POSTGRES_PORT="5432"
    export POSTGRES_DB="your_database_name"
    export POSTGRES_USER="your_database_user"
    export POSTGRES_PASSWORD="your_database_password"

Do not commit passwords, connection strings, or customer data to this repository.

### 2. Create the Bronze table

The SQL filename retains its original spelling:

    psql -U your_database_user -d your_database_name -f sql/bronze._layer.sql

### 3. Load the source data

The default source file is data/raw/marketing_campaign_dataset.csv.

    python -m pip install pandas sqlalchemy psycopg2-binary
    python scripts/ingestion.py

You can provide a different CSV location with the --input argument.

### 4. Create the Silver view

    psql -U your_database_user -d your_database_name -f sql/sliver_layer.sql

The filename retains the existing “sliver” spelling for compatibility with the repository history.

### 5. Build Gold aggregates

    python scripts/manipulation.py

The script creates campaign-, channel-, and segment-level aggregates in the marketing_gold schema.

## Analytical considerations

- Validate the meaning and scale of conversion rate, acquisition cost, and ROI before comparing KPIs.
- A ratio with a zero denominator is undefined; the Python transformation preserves such results as null.
- The ingestion script truncates and reloads the Bronze table inside a transaction. Use a dedicated learning database, not a shared production table.
- The Gold tables are generated from the Silver view. Re-run the transformation after refreshing source records.
- The repository contains learning materials and pipeline components; it does not include a deployed dashboard or a live marketing-data service.

## License

See the LICENSE file for the applicable terms.
