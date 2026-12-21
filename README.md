# Customer Churn & Retention Analysis (AI Triage & A/B Testing)

## Overview
Fintech trading apps receive thousands of user reviews every week, making it difficult to tell which product bugs actually cause paying traders to leave and whether retention offers work. In this project, I used the **Gemini API** to classify **600 real Play Store reviews** across **13 Indian trading apps**, joined those tags with user brokerage data in **SQL**, conducted **Statistical Hypothesis & A/B Testing**, and built an interactive **Power BI** dashboard.

## Workflow & Tools
- **Python & Gemini API (`google-genai`, `pydantic`):** Automated classification of 600 raw app reviews into structured sentiment and root-cause complaint categories (`tag_reviews.py`), outputting `tagged_reviews.csv`.
- **SQL & Python EDA (`sqlite3`, `sqlalchemy`, `seaborn`, `matplotlib`):** Joined review tags with user spending and churn records in SQLite to calculate revenue lost per complaint category and inspect spending distributions across trader segments (`retention_analysis.ipynb`).
- **Hypothesis Testing & A/B Testing (`scipy`):** Ran an independent t-test confirming that bug complaints significantly lower monthly brokerage spend (**p < 0.05**), and evaluated a **randomized A/B retention experiment** (Chi-Square test, **p < 0.0001**) comparing a **Zero Brokerage Pass** against a **No-Offer control group**.
- **Power BI (`DAX`):** Built a 1-page interactive dashboard (`churn-retention-ai-project.pbix`) tracking churn rates, monthly revenue lost by complaint and city, A/B offer lift, and segment-level drill-downs.

## Key Findings
- **Churn & Revenue Leakage:** Overall churn stood at **24.67%** across 600 users, resulting in **₹223K** in lost monthly brokerage revenue.
- **Top Root Causes:** **Chart UI Bugs (₹68K)** accounted for the largest share of lost revenue, followed by **Order Execution (₹26K)** and **Brokerage Charges (₹24K)**.
- **Regional Impact:** Across Indian cities, **Mumbai (₹59K)**, **Pune (₹46K)**, and **Raipur (₹37K)** recorded the highest monthly revenue losses.
- **A/B Test Validation:** Offering a **Zero Brokerage Pass** reduced churn among at-risk users by **26.86%** (dropping churn from **58.5%** in the control group to **31.7%** in the treatment group).

## Dashboard & Visuals
![Power BI Dashboard](dashboard_overview.png)
![A/B Test Results](ab_test_retention.png)
