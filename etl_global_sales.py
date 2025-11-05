#!/usr/bin/env python3
"""
ETL: Global Sales Insights
- Load synthetic CSVs
- Clean / normalize
- Build SQLite star schema
- Export clean orders + dim tables for BI (Power BI / Looker Studio)
"""
import os
import pandas as pd
import sqlite3

BASE = os.path.dirname(__file__)
DATA = os.path.join(BASE, "data")
DB   = os.path.join(BASE, "sales.db")

# Load
customers = pd.read_csv(os.path.join(DATA, "customers.csv"))
products  = pd.read_csv(os.path.join(DATA, "products.csv"))
orders    = pd.read_csv(os.path.join(DATA, "orders.csv"), parse_dates=["order_date","ship_date"])
date_dim  = pd.read_csv(os.path.join(DATA, "date_dim.csv"), parse_dates=["date"])

# Basic cleaning
orders["discount_rate"] = orders["discount_rate"].fillna(0.0).clip(0, 0.9)
orders["quantity"] = orders["quantity"].clip(lower=1)

# Derive date keys
date_dim["date_key"] = date_dim["date"].dt.strftime("%Y%m%d").astype(int)
orders["order_date_key"] = orders["order_date"].dt.strftime("%Y%m%d").astype(int)
orders["ship_date_key"]  = orders["ship_date"].dt.strftime("%Y%m%d").astype(int)

# Select / order columns for fact table
fact_orders = orders[[
    "order_id","order_date_key","ship_date_key","customer_id","product_id","channel",
    "region","country","currency","fx_rate_to_usd",
    "quantity","unit_price","unit_cost","discount_rate",
    "gross_sales","discount_amount","net_sales","cogs","profit","sales_usd","profit_usd"
]].copy()

# Write to SQLite (star schema: dim_customer, dim_product, dim_date, fact_orders)
with sqlite3.connect(DB) as conn:
    customers.to_sql("dim_customer", conn, if_exists="replace", index=False)
    products.to_sql("dim_product",  conn, if_exists="replace", index=False)
    date_dim.rename(columns={"date":"date_actual"}, inplace=True)
    date_dim.to_sql("dim_date", conn, if_exists="replace", index=False)
    fact_orders.to_sql("fact_orders", conn, if_exists="replace", index=False)

# Export clean files for BI tools as well
clean_dir = os.path.join(BASE, "clean")
os.makedirs(clean_dir, exist_ok=True)
fact_orders.to_csv(os.path.join(clean_dir, "fact_orders.csv"), index=False)
customers.to_csv(os.path.join(clean_dir, "dim_customer.csv"), index=False)
products.to_csv(os.path.join(clean_dir, "dim_product.csv"), index=False)
date_dim.to_csv(os.path.join(clean_dir, "dim_date.csv"), index=False)

print("ETL complete. SQLite DB and clean CSVs written to:", BASE)
