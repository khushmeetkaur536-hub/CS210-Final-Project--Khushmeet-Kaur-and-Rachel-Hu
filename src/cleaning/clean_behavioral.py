import pandas as pd
import numpy as np

from src.config import DATA, PROCESSED, RESULTS, FILES

df = pd.read_csv(DATA / FILES["business"])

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
