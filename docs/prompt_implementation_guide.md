# OpenAI Mentoring Prompt: Quick Reference & Implementation Guide

## Overview

This guide helps you use the comprehensive Marketing Campaign Performance Analysis mentoring prompt effectively. The prompt is designed for **Certified Data Analysts** expanding into marketing analytics, providing step-by-step guidance through discovery, analysis, dashboard building, and stakeholder communication.

---

## Why This Prompt Works for You

### Tailored to Your Expertise Level
- **Assumes advanced technical skills**: SQL, Python, Power BI, Tableau proficiency
- **Bridges to marketing analytics**: Explains business concepts (CAC, ROI, attribution)
- **Avoids hand-holding**: Uses Socratic method instead of direct answers
- **Emphasizes business context**: Connects technical outputs to stakeholder decisions

### Prompt Engineering Best Practices Applied
| Practice | How It's Used |
|----------|---------------|
| **Chain-of-Thought** | 6 sequential phases guide logical progression from discovery → insights → delivery |
| **Few-Shot Examples** | Code templates, dashboard specs, summary format provided as models |
| **Progressive Disclosure** | Starts with essentials, reveals advanced techniques (cohort analysis, attribution, ML) |
| **Structured Context** | Business context, dataset details, success criteria defined upfront |
| **Socratic Method** | 20+ critical thinking questions encourage reflection before asking AI |

---

## How to Use the Prompt

### Step 1: Prepare Your Workspace
```bash
# Create a project folder structure
marketing_analysis/
├── data/
│   ├── raw/
│   │   └── kaggle_marketing_dataset.csv
│   └── processed/
│       └── cleaned_data.csv
├── notebooks/
│   ├── 01_eda.ipynb
│   ├── 02_segmentation.ipynb
│   └── 03_statistical_analysis.ipynb
├── dashboards/
│   ├── marketing_dashboard.pbix (Power BI)
│   └── marketing_dashboard.twbx (Tableau)
├── reports/
│   ├── executive_summary.pptx
│   └── analysis_documentation.md
└── prompts/
    └── mentoring_prompt.md (The main prompt file)
```

### Step 2: Copy the Prompt
- Go to the main prompt file: `marketing_analysis_mentoring_prompt.md`
- Copy the entire content from "You are a Senior Marketing Analytics Mentor..." through to the end
- Keep it accessible (save as a text file, bookmark, or note)

### Step 3: Set Up ChatGPT/Claude for Maximum Effectiveness
**Option A: Custom Instructions (ChatGPT Plus)**
1. Go to ChatGPT Settings → Custom Instructions
2. Paste the prompt system role section:
   ```
   You are a Senior Marketing Analytics Mentor and Data Strategy Advisor with expertise in:
   - Advanced data analysis methodologies (EDA, segmentation, hypothesis testing)
   - Marketing analytics frameworks and KPI design
   [... continue with full system role ...]
   ```
3. This ensures consistent mentoring approach across all conversations

**Option B: Conversation Starter (Free or All Users)**
1. Start a new conversation
2. First message: Paste the full prompt
3. Follow with: "I'm ready to begin Phase 1: Project Discovery. Here's my dataset info: [share first rows]"

### Step 4: Follow the Phase-by-Phase Journey

#### Phase 1: Project Discovery (Week 1)
**Your Actions:**
1. Download the Kaggle dataset
2. Load and explore: `df.head()`, `df.info()`, `df.describe()`
3. Answer the "Initial Exploration Questions" in the prompt
4. Share findings with ChatGPT for validation

**ChatGPT Role:**
- Validates your understanding of business context
- Flags missing data or quality issues
- Refines your analytical scope
- Suggests segmentation approaches

**Deliverable:**
- Data quality report (nulls, duplicates, outliers)
- Business context document (audience, decision, success metrics)

---

#### Phase 2: Core Analysis (Week 2-3)
**Your Actions:**
1. **Question 1 - Segment Analysis**: Group by age, income, customer status
   ```python
   # Example structure
   segment_analysis = df.groupby('age_bracket').agg({
       'conversion': 'sum',
       'contacts': 'count',
       'spend': 'sum',
       'revenue': 'sum'
   })
   segment_analysis['conversion_rate'] = segment_analysis['conversion'] / segment_analysis['contacts']
   segment_analysis['roi'] = (segment_analysis['revenue'] - segment_analysis['spend']) / segment_analysis['spend']
   ```

2. **Question 2 - Campaign Performance**: Rank campaigns by conversion rate, ROI
   ```python
   campaign_analysis = df.groupby('campaign_type').agg({
       'conversion': 'sum',
       'contacts': 'count',
       'spend': 'sum'
   })
   # Calculate metrics and rank
   ```

3. **Question 3 - Influence Factors**: Correlation analysis + logistic regression
   ```python
   # Correlation heatmap
   sns.heatmap(df[['age', 'income', 'conversion']].corr(), annot=True)
   
   # Logistic regression
   from sklearn.linear_model import LogisticRegression
   lr = LogisticRegression()
   lr.fit(X_features, y_conversion)
   ```

**ChatGPT Role:**
- Reviews your analysis code for bugs and efficiency
- Validates statistical interpretations
- Suggests visualizations for each finding
- Challenges assumptions ("Have you tested for multicollinearity?")

**Deliverable:**
- Python notebook with cleaned, analyzed, commented code
- Statistical test results (p-values, effect sizes)
- 3-5 key findings per question (quantified)

---

#### Phase 3: Dashboard Design (Week 3-4)
**Your Actions:**
1. **Design phase first** (before building):
   - Define KPI hierarchy (north star metric + 5 supporting)
   - Sketch 5 dashboard views on paper or Figma
   - Create metric dictionary (definition, formula, data source for each KPI)

2. **Build in Power BI or Tableau**:
   ```powerbi-dax
   // Power BI example
   Conversion_Rate = DIVIDE(SUM(Fact[Conversions]), SUM(Fact[Contacts]), 0)
   ROI_Percent = DIVIDE(SUM(Fact[Revenue]) - SUM(Fact[Spend]), SUM(Fact[Spend]), 0) * 100
   CAC = DIVIDE(SUM(Fact[Spend]), SUM(Fact[New_Customers]), 0)
   ```

3. **Build 5 views**:
   - View 1: Executive Summary (KPI cards + 1 key visual)
   - View 2: Campaign Performance (table + ranked bar chart)
   - View 3: Segment Analysis (heatmap + bubble chart)
   - View 4: Channel Effectiveness (ROI comparison)
   - View 5: Trends (time-series line charts)

4. **Add interactivity**:
   - Filters: By campaign, channel, date range, segment
   - Drill-down: Campaign → Channel → Segment
   - Tooltips: Hover explanations for each metric

**ChatGPT Role:**
- Reviews dashboard design for clarity and storytelling flow
- Suggests color palettes and visual types
- Helps troubleshoot DAX/Tableau calculations
- Reviews dashboard for accessibility and usability

**Deliverable:**
- Power BI (.pbix) or Tableau (.twbx) file
- Dashboard design specification (5-view layout document)
- Data dictionary (all metrics with formulas)

---

#### Phase 4: Insights & Executive Summary (Week 4)
**Your Actions:**
1. **Extract 3 key insights** from your analysis:
   - Insight 1: Best-performing segment + business impact + recommendation
   - Insight 2: Underperforming campaign or channel + root cause hypothesis + action
   - Insight 3: Optimization opportunity (budget reallocation, channel mix, targeting)

2. **Create one-page summary**:
   - 4 KPI cards (conversion %, spend, CAC, ROI)
   - 3 insight bullets with business context
   - 3-tiered recommendations (immediate, 90-day, strategic)
   - Dashboard link + refresh schedule

3. **Prepare presentation** (if sharing with stakeholders):
   - Elevator pitch (1 minute): The headline insight
   - 30-minute deep dive: Findings + dashboard walkthrough + recommendations
   - Leave-behind: One-page summary + dashboard export

**ChatGPT Role:**
- Helps you frame insights for different audiences (executive vs. analyst)
- Challenges vague recommendations ("What specific $ amount should reallocate?")
- Refines storytelling (inverted pyramid: headline → data → context → action)
- Provides language for non-technical stakeholders

**Deliverable:**
- One-page executive summary (PDF)
- Presentation slides (PowerPoint)
- 30-minute presentation script (talking points)

---

#### Phase 5: Documentation & Reproducibility (Ongoing)
**Your Actions:**
1. Document your methodology:
   ```markdown
   # Marketing Campaign Analysis - Methodology
   
   ## Segmentation Approach
   - Age: Brackets of 10 years (18-27, 28-37, etc.)
   - Income: Quartiles (Q1-Q4)
   - Rationale: Improves interpretability vs. continuous variables
   
   ## Statistical Tests
   - Chi-square test: Independence between categorical variables and conversion
   - Logistic regression: Probability of conversion given features
   - Assumptions checked: [details]
   
   ## Limitations
   - Analysis excludes retargeting campaigns (data not available)
   - CAC calculation assumes all conversions attributed to recent campaign
   - [Other limitations]
   ```

2. Clean your code:
   - Add comments explaining every major section
   - Use descriptive variable names
   - Include data validation checks
   - Version control (GitHub with commit messages)

3. Create data dictionary:
   ```markdown
   | Metric | Definition | Formula | Data Source | Owner |
   |--------|-----------|---------|-------------|-------|
   | Conversion Rate | % of contacts who converted | Conversions / Contacts | Fact table | Marketing |
   | CAC | Cost to acquire one customer | Total Spend / New Customers | Fact table | Finance |
   | ROI | Return on investment | (Revenue - Spend) / Spend | Fact table | Marketing |
   ```

**ChatGPT Role:**
- Reviews code for clarity and best practices
- Validates methodology is sound and reproducible
- Helps write clear, non-technical documentation

**Deliverable:**
- Clean, commented Python/SQL code (GitHub repo)
- Methodology document
- Data dictionary
- README file with project overview

---

## Advanced Moves: Using the Prompt for Iteration

### When You Get Stuck
Reference the specific phase or principle in the prompt:

**Example 1: Unclear how to segment**
> "I'm in Phase 2, Question 1 (Segment Analysis). I'm unsure whether to segment by age brackets or continuous age variable. Per your 'Guiding Framework,' which approach makes more business sense for Waffarha marketing campaigns?"

**Example 2: Dashboard overcrowded**
> "I'm in Phase 3 (Dashboard Design). My campaign performance view has 12 visuals and feels cluttered. Using your '5-view architecture,' which visuals are most critical for stakeholders, and which can move to a secondary 'detail' page?"

**Example 3: Statistical significance concerns**
> "In Phase 2, Question 3, I found that customers with income >$100K convert 15% vs. 8% for others. But the sample size for high-income is only n=45. Per your 'Critical Thinking Questions,' is this finding statistically reliable?"

### When You're Ready for Advanced Techniques
The prompt includes optional deep dives at the end. Reference them:

> "I'm completing Phase 2 and considering the 'Advanced Techniques' section. I want to build a **Predictive Model** to identify high-propensity customers for Waffarha. Should I use logistic regression or random forest? What's the tradeoff?"

---

## Timeline Options

### Compressed Timeline (2 Weeks)
- Days 1-2: Discovery (Phase 1)
- Days 3-6: Core analysis (Phase 2) - focus on Q1 + Q2 only
- Days 7-11: Dashboard (Phase 3) - 3 views instead of 5
- Days 12-14: Summary & delivery (Phase 4)
- **Outcome**: Functional analysis, basic dashboard, executive summary

### Standard Timeline (4 Weeks)
- Week 1: Discovery + data quality (Phase 1)
- Week 2: All three analysis questions (Phase 2)
- Week 3: Full dashboard build + interactive features (Phase 3)
- Week 4: Insights, summary, documentation (Phase 4-5)
- **Outcome**: Comprehensive analysis, polished dashboard, detailed documentation

### Thorough Timeline (8 Weeks)
- Weeks 1-2: Discovery, profiling, data quality (Phase 1)
- Weeks 3-4: Core analysis with statistical rigor + sensitivity tests (Phase 2)
- Weeks 5-6: Dashboard design + build + usability testing (Phase 3)
- Week 7: Advanced techniques (cohort analysis, attribution, ML) (Phase 6)
- Week 8: Final summary, stakeholder presentation, documentation (Phase 4-5)
- **Outcome**: Enterprise-grade analysis, optimized dashboard, advanced models

---

## Quick Reference: Key Questions to Ask ChatGPT

### Discovery Phase
- "Help me refine the business context. Who are the key stakeholders, and what decisions will this analysis drive?"
- "I've identified these three analytical questions. Are they SMART (Specific, Measurable, Actionable, Relevant, Time-bound)?"

### Analysis Phase
- "I found this correlation/trend. Is it statistically significant? Have I tested alternative hypotheses?"
- "My recommendation is to increase email budget by 20%. Should I estimate the expected ROI impact?"

### Dashboard Phase
- "I have 20 visuals I want to include. Using the 'progressive disclosure' principle, which 5 are most critical?"
- "I'm building in [Power BI/Tableau]. How do I optimize performance for 2.2M+ row dataset?"

### Insights Phase
- "Can you help me frame this finding for a C-suite audience? What's the one-sentence headline?"
- "My recommendation to pause Campaign XYZ is controversial. How do I present it diplomatically with caveats?"

### Refinement Phase
- "I'm in week 2 and feeling stuck. Can we do a 15-minute async review of my current analysis?"
- "The dashboard is 80% done. What's missing? What quick wins can I add this week?"

---

## Prompt Engineering Tips for Better Mentoring

### Principle 1: Provide Context Upfront
Instead of:
> "Help me analyze my data."

Do this:
> "I'm a certified data analyst with Python and Power BI expertise, analyzing a Kaggle marketing dataset with 2,200 customers, 35 features. The business goal is to optimize campaign ROI. I'm in Phase 2 (core analysis) and need to answer: Which customer segment converts best? Here's my data sample: [paste]"

### Principle 2: Reference the Framework
Instead of:
> "How should I visualize this?"

Do this:
> "Per Phase 3 (Dashboard Design) of the mentoring prompt, I need to choose visuals for campaign performance. I'm thinking horizontal bar chart (campaigns ranked by conversion rate) + bubble chart (ROI vs. spend). Does this align with the recommended 'multiple dimensions' approach?"

### Principle 3: Show Your Work First
Instead of:
> "How do I do logistic regression?"

Do this:
> "I built a logistic regression model predicting conversion from age, income, channel. [share code & output]. The model accuracy is 78%. Are these coefficients interpretable for business stakeholders?"

### Principle 4: Ask for Iteration, Not Answers
Instead of:
> "Is my conclusion right?"

Do this:
> "I concluded that email is best-performing channel. But sample size is small (n=180). What questions should I ask to validate this is real vs. noise?"

---

## Customization for Your Specific Project

The prompt is built for Waffarha marketing campaigns but is adaptable:

### To Use for a Different Company/Dataset
1. Replace "Waffarha" with your company name throughout
2. Update "Key fields" to match your actual dataset columns
3. Modify "North Star Metric" to fit your business (e.g., LTV instead of ROI)
4. Adjust timeline based on dataset size and complexity

### To Use for a Different Type of Analysis
- **E-commerce Product Analysis**: Replace campaigns with products, conversions with purchases
- **Customer Churn Analysis**: Replace campaign performance with retention rates, add churn predictors
- **Sales Pipeline Analysis**: Replace campaigns with sales stages, add deal velocity metrics
- **HR Analytics**: Replace campaigns with recruiting channels, conversions with hires

### To Customize for Your BI Tool
The prompt includes Power BI and Tableau examples. Adjust:
- **Google Data Studio**: Use simpler formulas, focus on UI limitations
- **Looker**: Emphasize LookML and explore structure
- **Qlik**: Highlight associative engine and set analysis

---

## Success Metrics for Your Project

### Quality Indicators
- [ ] Analysis answers all three core questions with supporting data
- [ ] Dashboard is interactive and tells a clear story
- [ ] Executive summary is one page and uses business language
- [ ] Code is clean, commented, and reproducible
- [ ] Recommendations are specific (not "improve marketing")

### Stakeholder Indicators
- [ ] Audience can summarize findings in one sentence
- [ ] Recommendations are actionable (not "study more")
- [ ] Dashboard is used weekly (not abandoned)
- [ ] Results inform 2+ business decisions in next 90 days

### Your Professional Development
- [ ] You deepened marketing analytics expertise (not just BI tool skill)
- [ ] You practiced business storytelling (not just data analysis)
- [ ] You built a portfolio project (GitHub + dashboard to share with clients)
- [ ] You're confident handling similar projects independently

---

## Final Thoughts

This mentoring prompt is designed to be a **dialogue partner**, not a replacement for your expertise. The best results come when you:

1. **Do the thinking first**: Use the "Ask Yourself" questions in Phase 2-3 before asking ChatGPT
2. **Show your work**: Share code, visuals, findings for feedback
3. **Challenge assumptions**: When ChatGPT suggests something, ask "Why?" and "What's the downside?"
4. **Iterate ruthlessly**: First draft → feedback → refinement → final output is the reality

Think of the AI as a senior analyst who's read 500 marketing reports and can spot patterns, but **you** are the expert on your specific business, data, and stakeholders.

---

**Happy analyzing! 🚀**

For questions or refinements to this prompt, share feedback with the mentoring system. This is v1.0; continuous improvement is expected.
