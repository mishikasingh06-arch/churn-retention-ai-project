# Customer Churn & Retention Analysis (AI Triage & A/B Testing)

## Overview
Fintech trading apps receive thousands of user reviews every week, making it difficult to tell which product bugs actually cause paying traders to leave and whether retention offers work. In this project, I used the **Gemini API** to classify **600 real Play Store reviews** across **13 Indian trading apps**, joined those tags with user brokerage data in **SQL**, conducted **Statistical Hypothesis & A/B Testing**, and built an interactive **Power BI** dashboard.

## Workflow & Tools
- **Python & Gemini API (`google-genai`, `pydantic`):** Automated classification of 600 raw app reviews into structured sentiment and root-cause complaint categories (`tag_reviews.py`), outputting `tagged_reviews.csv`.
- **SQL & Python EDA (`sqlite3`, `sqlalchemy`, `seaborn`, `matplotlib`):** Joined review tags with user spending and churn records in SQLite to calculate revenue lost per complaint category and inspect spending distributions across trader segments (`retention_analysis.ipynb`).
- **Hypothesis Testing & A/B Testing (`scipy`):** Ran an independent t-test confirming that bug complaints significantly lower monthly brokerage spend (**p < 0.05**), and evaluated a **randomized A/B retention experiment** (Chi-Square test, **p < 0.0001**) comparing a **Zero Brokerage Pass** against a **No-Offer control group**.
- **Power BI (`DAX`):** Built a 1-page interactive dashboard (`churn-retention-ai-project.pbix`) tracking churn rates, monthly revenue lost by complaint and city, A/B offer lift, and segment-level drill-downs.

## Key Findings & Recommendations
- Out of 600 app users, **24.67%** stopped using the platform, costing **₹223K** in lost monthly brokerage fees.
- **Chart UI Bugs (₹68K)** caused nearly three times more lost revenue than any other issue, followed by **Order Execution (₹26K)** and **Brokerage Charges (₹24K)**. **Recommendation:** Focus engineering work on fixing chart crashes and order delays during busy market hours before building new app features.
- In the A/B test, giving unhappy users a **Zero Brokerage Pass** cut their churn rate from **58.5%** down to **31.7%** (a **26.86%** drop), with **Mumbai (₹59K)**, **Pune (₹46K)**, and **Raipur (₹37K)** seeing the biggest losses. **Recommendation:** Automatically offer a free 30-day Zero Brokerage Pass to active traders right after they report a chart glitch or order issue.

## Dashboard
![Power BI Dashboard](dashboard_overview.png)

