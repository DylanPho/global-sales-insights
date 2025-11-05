# Global Sales Insights Dashboard (Starter Kit)

This project gives you a complete, portfolio-ready analytics pipeline:

- **Synthetic sales dataset** (orders, customers, products, date dimension)
- **ETL** with pandas to a **SQLite** star schema
- Exported clean CSVs for **Power BI**, **Tableau**, or **Looker Studio**
- Suggested **KPIs, visuals, and DAX measures** for a polished dashboard

## 1. Quickstart

```bash
# 1) (Optional) create a venv and install deps
pip install pandas numpy

# 2) Run the ETL
python etl_global_sales.py
```

Outputs:
- `sales.db` (SQLite) with tables: `dim_customer`, `dim_product`, `dim_date`, `fact_orders`
- `clean/` directory with `fact_orders.csv`, `dim_*.csv` for BI tools

## 2. Data Model (Star Schema)

**fact_orders** (one row per order line):
- order_id, order_date_key, ship_date_key
- customer_id, product_id
- region, country, channel, currency, fx_rate_to_usd
- quantity, unit_price, unit_cost, discount_rate
- gross_sales, discount_amount, net_sales, cogs, profit
- sales_usd, profit_usd

**dim_customer**: customer_id, customer_name, region, country, currency  
**dim_product**: product_id, product_name, category, unit_cost, unit_price  
**dim_date**: date_key, date_actual, year, quarter, month, month_name, week, day, weekday

## 3. KPIs

- **Revenue (USD):** SUM(fact_orders[sales_usd])  
- **Profit (USD):** SUM(fact_orders[profit_usd])  
- **Profit Margin:** DIVIDE([Profit (USD)], [Revenue (USD)])  
- **Avg Order Value (USD):** AVERAGE(fact_orders[sales_usd])  
- **Units Sold:** SUM(fact_orders[quantity])  

## 4. Power BI Pages (Suggested)

1. **Executive Overview**
   - Cards: Revenue, Profit, Margin %, Units, AOV
   - Line chart: Revenue by Month (Date Hierarchy)
   - Bar chart: Revenue by Region / Category
   - Map: Revenue by Country
   - Slicer: Year, Channel, Category

2. **Category & Product Performance**
   - Matrix: Category → Product with Revenue, Units, Profit
   - Pareto chart: Top N products by Revenue
   - Decomposition Tree (optional): Profit → Category → Country

3. **Customer & Geography**
   - Bar: Revenue by Country (stacked by Channel)
   - Table: Top 20 customers by Revenue & Profit
   - KPI trend: Repeat purchase rate (optional proxy via multiple orders)

4. **Operations**
   - Ship vs Order lag (days)
   - On-time shipping rate (target <= 7 days, adjustable)

## 5. DAX Measures (copy into Power BI)

```DAX
Revenue USD := SUM(fact_orders[sales_usd])
Profit USD := SUM(fact_orders[profit_usd])
Profit Margin % := DIVIDE([Profit USD],[Revenue USD])

Units Sold := SUM(fact_orders[quantity])
AOV USD := DIVIDE([Revenue USD], DISTINCTCOUNT(fact_orders[order_id]))

Orders := DISTINCTCOUNT(fact_orders[order_id])

-- Shipping SLA
Ship Days := AVERAGEX(fact_orders, fact_orders[ship_date_key] - fact_orders[order_date_key])
```

> **Note**: For `Ship Days`, consider creating a date table relationship and use DATEDIFF on actual dates if preferred.

## 6. Portfolio Notes (README tips)

**Problem:** Executives lacked unified visibility into multi-country sales performance.  
**Solution:** Built an end-to-end pipeline that integrates raw sales, enriches with product & customer data, and delivers a Power BI dashboard with currency normalization to USD.  
**Impact:** Reduces reporting time ~70%, adds drilldowns by region/category, and introduces SLA visibility for operations.

## 7. Next Steps / Enhancements

- Add **incremental refresh** and daily scheduled ETL
- Push data into **BigQuery** or **Postgres** (swap SQLite)
- Integrate **dbt** for transformations and testing
- Add **forecasting** (Prophet) and **anomaly detection**
- Publish dashboard to Power BI Service with Row-Level Security (RLS)
