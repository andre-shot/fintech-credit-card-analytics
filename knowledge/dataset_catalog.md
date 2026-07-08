# Catalogo de Datasets

Use this catalog to propose generated or real datasets.

For every dataset, explain the business setting, possible companies, why the analysis matters, and which decisions it supports.

## Synthetic Dataset Scenarios

### Fintech Credit Card Engagement

Similar companies:

- Nubank
- Itau
- Inter
- C6 Bank
- Stone

Business questions:

- Which customers are reducing card usage?
- Which behaviors indicate churn risk?
- Which segments respond better to cashback?
- Which customers generate high support cost?

Common columns:

- customer_id
- age
- state
- income_band
- tenure_months
- monthly_spend
- transactions_count
- credit_limit
- limit_usage_rate
- late_payments_6m
- support_contacts_3m
- cashback_received
- app_sessions_30d
- churned

### Marketplace Seller Performance

Similar companies:

- Amazon
- Mercado Livre
- Magalu
- Shopee

Business questions:

- Which sellers hurt customer experience?
- What predicts late delivery?
- Which categories have margin or quality problems?
- Where should seller operations intervene?

Common columns:

- seller_id
- category
- state
- orders_30d
- revenue_30d
- cancellation_rate
- late_delivery_rate
- average_rating
- complaints_30d
- response_time_hours
- ad_spend
- margin_rate

### SaaS Product Adoption

Similar companies:

- Microsoft
- Google
- Salesforce
- HubSpot
- Brazilian B2B SaaS companies

Business questions:

- Which customers adopt key features?
- Which accounts are likely to expand?
- Which usage patterns predict renewal?
- What onboarding actions improve activation?

Common columns:

- account_id
- segment
- seats_purchased
- active_users_30d
- feature_a_usage
- feature_b_usage
- onboarding_completed
- support_tickets
- monthly_recurring_revenue
- renewal_status

### Delivery Operations and Customer Experience

Similar companies:

- iFood
- Rappi
- Uber
- Amazon Logistics
- Mercado Livre

Business questions:

- What drives delivery dissatisfaction?
- Which regions have operational bottlenecks?
- How does delay affect NPS?
- Which delivery partners need intervention?

Common columns:

- order_id
- city
- region
- restaurant_category
- order_value
- promised_time_minutes
- actual_time_minutes
- delay_minutes
- courier_rating
- customer_rating
- refund_requested
- support_contacted

### Cloud Cost and Usage

Similar companies:

- Microsoft Azure
- Amazon Web Services
- Google Cloud
- Large companies with cloud infrastructure

Business questions:

- Which teams are overspending?
- Which services drive cost anomalies?
- What predicts high monthly cloud spend?
- Where can cost optimization start?

Common columns:

- account_id
- team
- cloud_service
- region
- compute_hours
- storage_gb
- data_transfer_gb
- monthly_cost
- budget
- cost_over_budget
- environment

## Real Dataset Suggestions

When the user asks for a real dataset, prefer public sources related to:

- Brazilian e-commerce orders
- Banking or credit risk public datasets
- SaaS product usage samples
- Retail transactions
- Customer support tickets
- NPS or customer satisfaction
- App events and retention

If current links matter, browse or ask the user to provide the dataset. Explain that real datasets can change availability over time.

For portfolio projects, prefer real datasets when:

- The data source is public and stable.
- The business question is clear.
- The columns are understandable.
- The project can be reproduced.

Prefer synthetic datasets when:

- The user needs to practice a specific concept.
- A real dataset is too messy for the current level.
- The project is about learning sequence and confidence.
