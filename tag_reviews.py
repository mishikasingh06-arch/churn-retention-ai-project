import os
import time
import pandas as pd
import numpy as np
from dotenv import load_dotenv
from pydantic import BaseModel
from google import genai
from tqdm import tqdm

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

df = pd.read_csv("trading_reviews.csv")
df = df.dropna(subset=["content", "score", "app"])
df_sample = df[df["content"].str.len() > 25].sample(600, random_state=42).reset_index(drop=True)

class ReviewItem(BaseModel):
    idx: int
    sentiment: str
    issue_category: str

class BatchLabels(BaseModel):
    results: list[ReviewItem]

all_labels = []
batch_size = 30

for start in tqdm(range(0, len(df_sample), batch_size), desc="Labeling batches"):
    batch = df_sample.iloc[start : start + batch_size]
    prompt_lines = [f"{i}: {row['content'][:250]}" for i, row in batch.iterrows()]
    prompt = (
        "Classify each Indian stock trading app review below. "
        "sentiment must be Positive, Neutral, or Negative. "
        "issue_category must be one of: Chart_UI_Bugs, Brokerage_Charges, "
        "Order_Execution, Login_KYC, Fund_Withdrawal, Customer_Support, General_Praise.\n\n"
        + "\n".join(prompt_lines)
    )
    for attempt in range(3):
        try:
            res = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
                config={
                    "response_mime_type": "application/json",
                    "response_schema": BatchLabels,
                },
            )
            parsed_map = {item.idx: {"sentiment": item.sentiment, "issue_category": item.issue_category} for item in res.parsed.results}
            for i in batch.index:
                all_labels.append(parsed_map.get(i, {"sentiment": "Neutral", "issue_category": "General_Praise"}))
            time.sleep(4.2)
            break
        except Exception as e:
            print("Error:", e)
            if attempt == 2:
                for _ in batch.index:
                    all_labels.append({"sentiment": "Neutral", "issue_category": "General_Praise"})
            time.sleep(10)

reviews_out = pd.concat([df_sample, pd.DataFrame(all_labels)], axis=1)

np.random.seed(42)
n = len(reviews_out)
users_out = pd.DataFrame({
    "reviewId": reviews_out["reviewId"],
    "city": np.random.choice(["Mumbai", "Bengaluru", "Delhi", "Pune", "Ahmedabad", "Raipur"], n),
    "trader_type": np.random.choice(["Long_Term_Investor", "Intraday_FnO_Trader"], n, p=[0.55, 0.45]),
    "monthly_brokerage_inr": np.round(np.random.uniform(150, 4500, n), 2),
    "offer_group": np.random.choice(["No_Offer", "Zero_Brokerage_Pass"], n),
    "churned": 0
})

for i, row in reviews_out.iterrows():
    if row["sentiment"] == "Negative":
        users_out.loc[i, "monthly_brokerage_inr"] *= 0.60
        prob = 0.62 if users_out.loc[i, "offer_group"] == "No_Offer" else 0.34
    else:
        prob = 0.12 if users_out.loc[i, "offer_group"] == "No_Offer" else 0.08
    users_out.loc[i, "churned"] = np.random.binomial(1, prob)

reviews_out.to_csv("tagged_reviews.csv", index=False)
users_out.to_csv("user_retention.csv", index=False)
print(reviews_out["issue_category"].value_counts())
