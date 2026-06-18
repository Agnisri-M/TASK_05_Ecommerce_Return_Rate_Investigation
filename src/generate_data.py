"""
generate_data.py
Synthetic E-commerce Order & Return Dataset Generator
--------------------------------------------------------
This script creates a realistic fake dataset for the
"E-commerce Return Rate Investigation" project.

Run this once to create: data/ecommerce_orders.csv
"""

import numpy as np
import pandas as pd

# Reproducible random results
np.random.seed(42)

N = 5000  # total number of orders

categories = ["Electronics", "Clothing", "Footwear", "Home & Kitchen",
              "Beauty", "Toys", "Books", "Sports"]

# Each category has its own "base return tendency" (some categories return more)
category_return_bias = {
    "Electronics": 0.20,
    "Clothing": 0.28,
    "Footwear": 0.25,
    "Home & Kitchen": 0.10,
    "Beauty": 0.08,
    "Toys": 0.07,
    "Books": 0.03,
    "Sports": 0.12,
}

order_id = np.arange(1, N + 1)
customer_id = np.random.randint(1000, 1800, size=N)  # some customers repeat
category = np.random.choice(categories, size=N, p=[0.18, 0.22, 0.15, 0.13, 0.10, 0.08, 0.07, 0.07])

price = np.round(np.random.gamma(shape=2.0, scale=40, size=N) + 10, 2)
discount_percent = np.round(np.random.choice(
    [0, 5, 10, 15, 20, 30, 40, 50],
    size=N,
    p=[0.25, 0.15, 0.15, 0.15, 0.12, 0.10, 0.05, 0.03]
), 0)

delivery_days = np.random.poisson(lam=4, size=N) + 1  # 1 to ~12 days typically
promised_days = np.random.choice([2, 3, 5, 7], size=N, p=[0.2, 0.3, 0.3, 0.2])
delivery_delay = np.clip(delivery_days - promised_days, a_min=-2, a_max=None)

customer_rating = np.clip(np.round(np.random.normal(loc=4.0, scale=1.0, size=N), 1), 1, 5)

# ---- Build return probability based on real-world-like logic ----
base_bias = np.array([category_return_bias[c] for c in category])

# Higher discount -> slightly higher return probability (impulse buys)
discount_effect = discount_percent / 500.0

# Delivery delay -> higher return probability
delay_effect = np.clip(delivery_delay, 0, None) * 0.012

# Low rating -> higher return probability
rating_effect = (3.5 - customer_rating) * 0.02
rating_effect = np.clip(rating_effect, 0, None)

# High price -> slightly higher return probability (more scrutiny)
price_effect = np.clip((price - 100) / 2500, 0, None)

return_prob = base_bias + discount_effect + delay_effect + rating_effect + price_effect
return_prob = np.clip(return_prob, 0.01, 0.85)

returned = np.random.binomial(1, return_prob)

df = pd.DataFrame({
    "order_id": order_id,
    "customer_id": customer_id,
    "category": category,
    "price": price,
    "discount_percent": discount_percent,
    "promised_delivery_days": promised_days,
    "actual_delivery_days": delivery_days,
    "delivery_delay_days": delivery_delay,
    "customer_rating": customer_rating,
    "returned": returned  # 1 = returned, 0 = kept
})

# Introduce a few missing values and duplicate rows (realistic messiness)
missing_idx = np.random.choice(df.index, size=30, replace=False)
df.loc[missing_idx, "customer_rating"] = np.nan

dup_rows = df.sample(15, random_state=1)
df = pd.concat([df, dup_rows], ignore_index=True)

df.to_csv("data/ecommerce_orders.csv", index=False)

print("Dataset created: data/ecommerce_orders.csv")
print("Shape:", df.shape)
print("Return rate: {:.2f}%".format(df["returned"].mean() * 100))