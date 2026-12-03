import pandas as pd
import numpy as np
import os

from src.config import data, processed, result, files

df = pd.read_csv(os.path.join(data / files["business"]))

print("Original shape:", df.shape)
print(df.head())
print(df.dtypes)

df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(r"[^a-z0-9]+", "_", regex=True)
)

missing_before = df.isna().sum()

df = df.drop_duplicates().copy()

for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()

df = df.dropna(subset=["customer_id"])
df = df[df["customer_id"].astype(str).str.strip() != ""]

assert df["customer_id"].is_unique

df["complaint_type"] = df["complaint_type"].fillna("Unknown")

nonnegative_columns = [
    "age",
    "tenure_months",
    "monthly_fee",
    "total_revenue",
    "monthly_logins",
    "weekly_active_days",
    "avg_session_time",
    "last_login_days_ago",
    "payment_failures",
    "support_tickets",
    "escalations",
    "avg_resolution_time",
    "features_used",
    "referral_count"
]

for col in nonnegative_columns:
    df.loc[df[col] < 0, col] = np.nan

df.loc[
    (df["weekly_active_days"] < 0) |
    (df["weekly_active_days"] > 7),
    "weekly_active_days"
] = np.nan

df.loc[
    (df["csat_score"] < 1) |
    (df["csat_score"] > 5),
    "csat_score"
] = np.nan

df.loc[
    (df["nps_score"] < -100) |
    (df["nps_score"] > 100),
    "nps_score"
] = np.nan

assert df["churn"].isin([0, 1]).all()

quality = pd.DataFrame({
    "missing_before": missing_before,
    "missing_after": df.isna().sum()
})

quality.to_csv(
    os.path.join(result / "metrics/business_quality.csv")
)

df.to_csvdf.to_csv(
    os.path.join(processed / "business_clean.csv"),
    index=False
)

print("Cleaned shape:", df.shape)
print(df.isna().sum())
print("Churn rate:", df["churn"].mean())