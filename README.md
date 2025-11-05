# 🌍 Global Sales Insights Dashboard  
[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)](https://www.python.org/)
[![Power BI](https://img.shields.io/badge/Power%20BI-Interactive%20Dashboard-F2C811?logo=power-bi&logoColor=black)](https://powerbi.microsoft.com/)
[![SQLite](https://img.shields.io/badge/SQLite-Star%20Schema-003B57?logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![pandas](https://img.shields.io/badge/pandas-Data%20Wrangling-150458?logo=pandas)](https://pandas.pydata.org/)
[![VS Code](https://img.shields.io/badge/VS%20Code-Development-007ACC?logo=visualstudiocode)](https://code.visualstudio.com/)

> 🧠 **End-to-end analytics pipeline:** Python ETL → SQLite Star Schema → Power BI Web Dashboard  

---

## 📊 Overview
The **Global Sales Insights Dashboard** is an end-to-end data analytics project showcasing how to transform, model, and visualize multi-country sales data.  
It begins with a **Python ETL pipeline** that generates and structures data into a **star schema**, and ends with an **interactive Power BI dashboard** for executives to monitor KPIs across time, category, region, and channel.

![Dashboard Preview Placeholder](https://via.placeholder.com/1000x550.png?text=Power+BI+Executive+Overview+Dashboard)

---

## ⚙️ Features
- **Automated ETL Pipeline (Python + pandas)** – cleans and normalizes multi-country sales data  
- **Star Schema Database** – scalable model using fact and dimension tables  
- **Interactive Power BI Dashboard** – dynamic visuals, slicers, and KPIs  
- **Dynamic DAX Measures** – real-time profitability and performance insights  
- **Hosted in Power BI Web** – accessible, interactive, and portfolio-ready  

---

## 📈 Dashboard Pages

### 🧭 Page 1 — Executive Overview
**Purpose:** High-level KPIs and trends  
**Visuals:**  
- KPI Cards → Revenue, Profit, Margin %, Units Sold, AOV  
- Line Chart → Monthly Revenue  
- Bar Charts → Revenue by Region & Category  
- Map → Revenue by Country  
- Slicers → Year, Channel, Category  

![Executive Overview Placeholder](https://via.placeholder.com/1000x500.png?text=Executive+Overview+Page)

---

### 📦 Page 2 — Category & Product Performance *(In Progress)*
- Matrix: Category → Product with Revenue, Profit, Units  
- Top-N Products by Revenue  
- Profitability Comparison Across Categories  

### 🌎 Page 3 — Customer & Geography *(Planned)*
- Top 20 Customers  
- Revenue by Country and Channel Mix  

### ⚙️ Page 4 — Operations *(Planned)*
- Shipping Lag & On-Time Delivery Analysis  

---

## 🧮 Key DAX Measures
```DAX
Revenue USD = SUM(fact_orders[sales_usd])
Profit USD = SUM(fact_orders[profit_usd])
Profit Margin % = DIVIDE([Profit USD], [Revenue USD])
Units Sold = SUM(fact_orders[quantity])
Orders = DISTINCTCOUNT(fact_orders[order_id])
AOV USD = DIVIDE([Revenue USD], [Orders])
```

---

## 🔄 ETL Pipeline Summary
**Workflow:**  
1. Generate synthetic raw sales data (8 countries, 6 categories, 3 channels)  
2. Normalize currencies → USD  
3. Compute KPIs: gross, discount, net sales, profit  
4. Store as a **star schema in SQLite (`sales.db`)**  
5. Export clean CSVs → `/clean/` for Power BI  

**Run locally**
```bash
pip install pandas numpy
python etl_global_sales.py
```

---

## 🧱 Data Model
**Star Schema Tables**
| Table | Description |
|--------|-------------|
| `fact_orders` | Transaction-level sales and profit |
| `dim_customer` | Region, country, and customer details |
| `dim_product` | Product category, unit cost, and price |
| `dim_date` | Calendar table with day, month, quarter, year fields |

**Relationships**
| From | To | Type |
|------|----|------|
| `fact_orders[customer_id]` | `dim_customer[customer_id]` | Many-to-One |
| `fact_orders[product_id]` | `dim_product[product_id]` | Many-to-One |
| `fact_orders[order_date_key]` | `dim_date[date_key]` | Many-to-One |

> Cross-filter direction = **Single** | Storage mode = **Import**

---

## 📂 Project Structure
```
global-sales-insights/
│
├── data/                     # Raw synthetic data (CSV)
├── clean/                    # Clean CSVs for Power BI import
├── etl_global_sales.py       # Python ETL script
├── sales.db                  # SQLite star schema
├── README.md                 # Documentation
└── global_sales_starter_kit.zip  # Full project archive
```

---

## 💻 Tech Stack
| Layer | Tools |
|--------|-------|
| **Data Engineering** | Python, pandas, numpy |
| **Database** | SQLite |
| **Visualization** | Power BI Web |
| **Environment** | VS Code |
| **Version Control** | Git & GitHub |

---

## 🧠 Learning Highlights
- Building reusable ETL pipelines in Python  
- Designing and implementing star schemas  
- Writing DAX measures for business KPIs  
- Creating Power BI dashboards with interactive slicers  
- Publishing datasets and reports in Power BI Web  

---

## 🧭 Example Results (Synthetic Data)
| Metric | Sample Value |
|--------|--------------|
| Total Revenue | $14.2 M |
| Total Profit | $4.8 M |
| Profit Margin | 33.8 % |
| Average Order Value | $612 |
| Units Sold | 24,750 |

---

## 🚀 Deployment & Sharing
- Dashboard hosted in **Power BI Web (My Workspace)**  
- **Semantic Model Name:** `Global Sales Insights Model`  
- **Report Name:** `Global Sales Insights Dashboard`  
- Public “Publish to Web” link available for demonstration (synthetic data only)  

---

## 🧩 Next Steps
- [ ] Add incremental refresh & daily automation (GitHub Actions)  
- [ ] Integrate with BigQuery / PostgreSQL  
- [ ] Add forecasting (Prophet)  
- [ ] Extend Power BI visuals (Decomposition Tree, Drillthroughs)  

---

## ✍️ Author
**Dylan Phoutthavong**  
📍 University of Colorado Denver  
🔗 [LinkedIn](https://www.linkedin.com/in/dpho) • [GitHub](https://github.com/DylanPho)

---

## 🪪 License
This project uses **synthetic data** and is free for educational and portfolio use.  
You may fork, modify, and attribute accordingly.
