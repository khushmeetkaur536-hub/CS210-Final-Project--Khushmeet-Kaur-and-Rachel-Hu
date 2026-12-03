from pathlib import Path
import os

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

data = os.path.join(root, "data")
processed = os.path.join(data, "processed")
result = os.path.join(root, "results")

os.makedirs(processed, exist_ok=True)
os.makedirs(os.path.join(result, "figures"), exist_ok=True)
os.makedirs(os.path.join(result, "metrics"), exist_ok=True)
os.makedirs(os.path.join(result, "predictions"), exist_ok=True)

the_static_columns_business = [
    "customer_id", "gender", "age", "customer_segment", "tenure_months", 
    "signup_channel", "contract_type", "monthly_fee", "total_revenue", 
    "payment_method", "discount_applied"
]

the_behavioral_columns_business = [
    "customer_id", "monthly_logins", "weekly_active_days", "avg_session_time", 
    "usage_growth_rate", "last_login_days_ago", "payment_failures", 
    "support_tickets", "csat_score", "escalations", "nps_score"
]

the_target_column_business = "churn"

customer_static_columns = [
    "customer_id", "age", "gender", "tenure", "subscription_type",
    "contract_length", "total_spend"
]

customer_behavioral_columns = [
    "customer_id", "usage_frequency", "support_calls",
    "payment_delay", "last_interaction"
]

files = {"business": "customer_churn_business_dataset.csv",
    "customer": "customer_churn_dataset-testing-master.csv"
}

static_columns_master = {
    "business": the_static_columns_business[1:],
    "customer": [
        "age", "gender", "tenure", "subscription_type", "contract_length", 
        "total_spend"
    ]
}

behavioral_columns_master = {
    "business": the_behavioral_columns_business[1:],
    "customer": [
        "usage_frequency", "support_calls", "payment_delay", "last_interaction"
    ]
}

madelater_columns = {
    "business": [
        "revenue_per_month",
        "tickets_per_login"
    ],
    "customer": [
        "spend_per_month",
        "calls_per_usage"
    ]
}