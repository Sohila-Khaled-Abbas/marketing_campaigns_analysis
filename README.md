# Marketing Campaign Performance Analysis & Dashboard

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/)
[![Power BI](https://img.shields.io/badge/Power%20BI-Enabled-orange.svg)](https://powerbi.microsoft.com/)
[![Tableau](https://img.shields.io/badge/Tableau-Supported-blue.svg)](https://www.tableau.com/)

## 📋 Overview

This project provides a comprehensive mentoring prompt system for **Data Analysts** expanding into marketing analytics. It guides you through analyzing marketing campaign performance for Waffarha, focusing on actionable insights, interactive dashboards, and business storytelling. The system leverages AI mentoring (e.g., ChatGPT) with structured phases, code templates, and best practices.

**Key Features:**

- **6-Phase Mentoring Framework**: From project discovery to advanced techniques.
- **AI-Assisted Development**: Socratic questioning and progressive disclosure.
- **Multi-Tool Support**: Power BI, Tableau, Google Data Studio.
- **Real-World Examples**: Interactive guides and troubleshooting.
- **Production-Ready Outputs**: Dashboards, reports, and reproducible code.

## 🚀 Quick Start

1. **Clone or Download** the repository.
2. **Review the Guides**:
   - Start with [docs/quick_start_guide.md](docs/quick_start_guide.md) for an overview.
   - Copy the main prompt from [docs/marketing_analysis_mentoring_prompt.md](docs/marketing_analysis_mentoring_prompt.md) to your AI tool.
3. **Set Up Your Environment**:
   - Install Python 3.8+ and required libraries (e.g., pandas, numpy).
   - Download the dataset from Kaggle or use [data/raw/marketing_campaign_dataset.csv](data/raw/marketing_campaign_dataset.csv).
4. **Begin Phase 1**: Follow [docs/prompt_implementation_guide.md](docs/prompt_implementation_guide.md) for step-by-step actions.

## 📁 Project Structure

```
marketing_analysis/
├── README.md                           # This file
├── data/
│   ├── processed/
│   │   └── cleaned_marketing_campaign.csv  # Cleaned dataset
│   └── raw/
│       └── marketing_campaign_dataset.csv  # Raw Kaggle dataset
├── docs/
│   ├── example_interactions_guide.md       # Real-world AI interaction examples
│   ├── marketing_analysis_mentoring_prompt.md  # Main AI mentoring prompt
│   ├── prompt_implementation_guide.md      # Phase-by-phase implementation
│   └── quick_start_guide.md                # Quick start overview
├── images/
│   └── pipeline.drawio                     # Pipeline diagram
├── notebooks/
│   ├── bronze_ingestion.ipynb              # Data ingestion notebook
│   └── gold_layer.ipynb                    # Analysis notebook
├── presentation/
├── reports/
│   └── message_bar/
│       └── Icons/                          # Report assets
│       └── theme/
│           └── neon_lagoon_1920x1080.json  # Theme config
├── scripts/
│   ├── ingestion.py                        # Data ingestion script
│   └── manipulation.py                     # Data manipulation script
└── sql/
    ├── bronze_layer.sql                    # Bronze layer queries
    └── sliver_layer.sql                    # Silver layer queries
```

## 📖 Phases & Workflow

| Phase                  | Goal                       | Deliverables                   | Duration          |
| ---------------------- | -------------------------- | ------------------------------ | ----------------- |
| 1. Project Discovery   | Understand data & scope    | Data profile, 3 core questions | Week 1            |
| 2. Core Analysis       | EDA, segmentation, stats   | Cleaned data, insights         | Week 2            |
| 3. Dashboard Building  | Interactive visuals        | Power BI/Tableau dashboard     | Week 3            |
| 4. Insights & Summary  | Actionable recommendations | Executive summary, slides      | Week 4            |
| 5. Documentation       | Reproducibility            | Code, docs, README             | Ongoing           |
| 6. Advanced Techniques | Cohort analysis, ML        | Enhanced models                | Optional (Week 8) |

For detailed actions, see [docs/prompt_implementation_guide.md](docs/prompt_implementation_guide.md).

## 💡 Usage Examples

- **AI Interaction**: Paste the prompt into ChatGPT and start with: "I'm in Phase 1. Here's my dataset info..."
- **Code Snippet**: Use Python for EDA:
  ```python
  import pandas as pd
  df = pd.read_csv('data/raw/marketing_campaign_dataset.csv')
  print(df.head())
  ```
- **Dashboard Tip**: In Power BI, create a matrix for conversion rates with sample size filters (see [docs/example_interactions_guide.md](docs/example_interactions_guide.md)).

## 🤝 Contributing

1. Fork the repo.
2. Create a feature branch.
3. Submit a pull request with detailed changes.
4. Follow the mentoring prompt for analysis contributions.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📞 Support

For questions, reference the docs or simulate AI mentoring. Built for data analysts by data analyst. 🚀
