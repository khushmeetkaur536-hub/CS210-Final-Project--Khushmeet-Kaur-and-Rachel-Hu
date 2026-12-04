CREATE TABLE IF NOT EXISTS business_customers (
    customer_id TEXT PRIMARY KEY,
    gender TEXT,
    age DOUBLE PRECISION,
    customer_segment TEXT,
    tenure_months DOUBLE PRECISION,
    signup_channel TEXT,
    contract_type TEXT,
    monthly_fee DOUBLE PRECISION,
    total_revenue DOUBLE PRECISION,
    payment_method TEXT,
    discount_applied TEXT
);

CREATE TABLE IF NOT EXISTS business_behavior (
    customer_id TEXT PRIMARY KEY,
    monthly_logins DOUBLE PRECISION,
    weekly_active_days DOUBLE PRECISION,
    avg_session_time DOUBLE PRECISION,
    usage_growth_rate DOUBLE PRECISION,
    last_login_days_ago DOUBLE PRECISION,
    payment_failures DOUBLE PRECISION,
    support_tickets DOUBLE PRECISION,
    csat_score DOUBLE PRECISION,
    escalations DOUBLE PRECISION,
    nps_score DOUBLE PRECISION,

    FOREIGN KEY (customer_id)
        REFERENCES business_customers(customer_id)
);

CREATE TABLE IF NOT EXISTS business_outcomes (
    customer_id TEXT PRIMARY KEY,
    churn INTEGER NOT NULL CHECK (churn IN (0, 1)),

    FOREIGN KEY (customer_id)
        REFERENCES business_customers(customer_id)
);

CREATE TABLE IF NOT EXISTS customer_customers (
    customer_id TEXT PRIMARY KEY,
    age DOUBLE PRECISION,
    gender TEXT,
    tenure DOUBLE PRECISION,
    subscription_type TEXT,
    contract_length TEXT,
    total_spend DOUBLE PRECISION
);

CREATE TABLE IF NOT EXISTS customer_behavior (
    customer_id TEXT PRIMARY KEY,
    usage_frequency DOUBLE PRECISION,
    support_calls DOUBLE PRECISION,
    payment_delay DOUBLE PRECISION,
    last_interaction DOUBLE PRECISION,

    FOREIGN KEY (customer_id)
        REFERENCES customer_customers(customer_id)
);

CREATE TABLE IF NOT EXISTS customer_outcomes (
    customer_id TEXT PRIMARY KEY,
    churn INTEGER NOT NULL CHECK (churn IN (0, 1)),

    FOREIGN KEY (customer_id)
        REFERENCES customer_customers(customer_id)
);