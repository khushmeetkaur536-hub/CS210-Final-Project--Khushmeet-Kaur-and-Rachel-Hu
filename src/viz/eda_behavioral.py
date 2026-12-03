import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

from src.config import processed, result

df = pd.read_csv(os.path.join(PROCESSED, "business_clean.csv"))

print(df.describe())

df.describe(include="all").to_csv(
    os.path.join(RESULTS, "metrics/business_summary.csv")
)

sns.countplot(data=df, x="churn")
plt.title("Business Customer Churn Distribution")
plt.xlabel("Churn")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig(os.path.join(results, "figures/business_churn.png"))
plt.close()

