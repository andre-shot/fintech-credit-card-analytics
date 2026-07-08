#!/usr/bin/env python3
"""Generate synthetic datasets for guided data analytics practice."""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd


def fintech_credit_card(rows: int, seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    states = np.array(["SP", "RJ", "MG", "BA", "PR", "RS", "PE", "CE", "GO", "DF"])
    income_bands = np.array(["low", "middle", "upper_middle", "high"])

    age = rng.integers(18, 66, rows)
    tenure = rng.integers(1, 85, rows)
    income = rng.choice(income_bands, rows, p=[0.25, 0.45, 0.22, 0.08])
    credit_limit = rng.normal(3500, 1700, rows).clip(500, 15000).round(2)
    monthly_spend = (credit_limit * rng.beta(2, 5, rows)).round(2)
    transactions = rng.poisson(lam=(monthly_spend / 180).clip(1, 50)).astype(int)
    late_payments = rng.poisson(0.35, rows)
    support_contacts = rng.poisson(0.7, rows)
    app_sessions = rng.poisson(18, rows)
    cashback = (monthly_spend * rng.uniform(0.001, 0.02, rows)).round(2)
    usage_rate = (monthly_spend / credit_limit).clip(0, 1.4).round(3)

    churn_score = (
        -1.8
        + late_payments * 0.55
        + support_contacts * 0.35
        - app_sessions * 0.025
        - tenure * 0.01
        + (usage_rate < 0.08) * 0.9
    )
    churn_probability = 1 / (1 + np.exp(-churn_score))
    churned = rng.binomial(1, churn_probability)

    return pd.DataFrame(
        {
            "customer_id": [f"CUST_{i:06d}" for i in range(1, rows + 1)],
            "age": age,
            "state": rng.choice(states, rows),
            "income_band": income,
            "tenure_months": tenure,
            "monthly_spend": monthly_spend,
            "transactions_count": transactions,
            "credit_limit": credit_limit,
            "limit_usage_rate": usage_rate,
            "late_payments_6m": late_payments,
            "support_contacts_3m": support_contacts,
            "cashback_received": cashback,
            "app_sessions_30d": app_sessions,
            "churned": churned,
        }
    )


def delivery_experience(rows: int, seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    cities = np.array(["Sao Paulo", "Rio de Janeiro", "Belo Horizonte", "Curitiba", "Recife", "Salvador"])
    categories = np.array(["pizza", "burger", "japanese", "brazilian", "healthy", "market"])

    promised = rng.integers(25, 70, rows)
    traffic_effect = rng.normal(8, 14, rows)
    actual = (promised + traffic_effect).clip(12, 130).round(0).astype(int)
    delay = actual - promised
    order_value = rng.normal(75, 35, rows).clip(18, 300).round(2)
    support_contacted = rng.binomial(1, np.clip(0.08 + (delay > 15) * 0.25 + (delay > 30) * 0.2, 0, 0.9))
    refund_requested = rng.binomial(1, np.clip(0.03 + (delay > 25) * 0.25 + support_contacted * 0.15, 0, 0.8))
    customer_rating = np.clip(5 - (delay > 5) * 0.7 - (delay > 20) * 1.1 - support_contacted * 0.6 + rng.normal(0, 0.6, rows), 1, 5).round(1)

    return pd.DataFrame(
        {
            "order_id": [f"ORD_{i:07d}" for i in range(1, rows + 1)],
            "city": rng.choice(cities, rows),
            "restaurant_category": rng.choice(categories, rows),
            "order_value": order_value,
            "promised_time_minutes": promised,
            "actual_time_minutes": actual,
            "delay_minutes": delay,
            "courier_rating": np.clip(rng.normal(4.4, 0.5, rows), 1, 5).round(1),
            "customer_rating": customer_rating,
            "refund_requested": refund_requested,
            "support_contacted": support_contacted,
        }
    )


SCENARIOS = {
    "fintech_credit_card": fintech_credit_card,
    "delivery_experience": delivery_experience,
}


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a synthetic training dataset.")
    parser.add_argument("--scenario", choices=SCENARIOS.keys(), default="fintech_credit_card")
    parser.add_argument("--rows", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output", type=Path, default=Path("training_dataset.csv"))
    args = parser.parse_args()

    df = SCENARIOS[args.scenario](args.rows, args.seed)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(args.output, index=False)
    print(f"Created {args.output} with {len(df)} rows and {len(df.columns)} columns.")


if __name__ == "__main__":
    main()
