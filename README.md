# Data-Driven Business Analysis of an Online Thrift Store

> **Subtitle:** Sales, Product, Inventory Velocity, Pricing & Profitability Analytics  
> **Author:** Data Analytics Team  
> **Date:** September 2026  
> **Scope:** Modules 1 & 2 Complete (Data Preprocessing, Feature Engineering, EDA, SQL Analytics, Business Insights & Recommendations)

---

## 1. Project Overview & Business Scenario

This project provides a comprehensive end-to-end business intelligence analysis of an online thrift store selling pre-owned, vintage, and new clothing items. 

By analyzing multi-snapshot web scrape datasets containing over 200,000 raw listing records across three sequential time periods, this project transforms unstructured product and availability data into actionable business strategy to solve inconsistent sales conversion, pricing inefficiencies, and inventory stagnation.

---

## 2. Business Problem Statement

An online thrift store is experiencing inconsistent inventory turnover and capital lockup despite catalog growth. The business lacks clear visibility into:
- Which product categories and brands generate the highest sales volume and revenue.
- How price points and discount depth off original retail price (MSRP) impact sell-through rates.
- Which items remain stagnant in inventory versus moving rapidly.
- Where pricing inefficiencies and operational friction exist in product re-listings.

---

## 3. Main Objectives

1. **Clean & Standardize Data:** Process raw multi-file CSV snapshot datasets, parse monetary strings, resolve duplicate listing IDs, handle uninformative inactive pages, and standardize brands, sizes, conditions, and product categories.
2. **Execute Business Analytics (EDA):** Perform quantitative exploratory data analysis across sales performance, product demand, price tier distributions, discount depth elasticity, and inventory status transition velocity.
3. **Build Production SQL Analytics Suite:** Develop reusable SQL query modules (`sql/01_sales_analysis.sql` through `sql/04_pricing_analysis.sql`) to query key business metrics.
4. **Deliver Evidence-Based Strategy:** Generate actionable recommendations for inventory sourcing, dynamic pricing, discount cap rules, and catalog management based strictly on empirical evidence.

---

## 4. Project Directory Structure

```
DA Project/
├── data/
│   ├── raw/
│   │   ├── Thrift_Store_A_English.csv       # Scrape A (Nov 13-15, 2018: 108,030 rows)
│   │   ├── Thrift_Store_B_English.csv       # Scrape B (Nov 18-21, 2018: 91,483 rows + enriched features)
│   │   └── Thrift_Store_C_English.csv       # Scrape C (Nov 17, 2018: 1,920 vintage rows)
│   └── processed/
│       ├── thrift_store_cleaned.csv         # Master Unified Verified Dataset (83,054 rows x 36 cols)
│       └── product_status_transitions.csv   # Inventory Status Transitions Dataset (34,604 rows)
│
├── src/
│   ├── data_cleaning.py                     # Module 1: Data cleaning, price parsing & standardization
│   ├── feature_engineering.py               # Module 1: Feature derivation (Discount $, %, Price/Discount Bins)
│   └── eda_analysis.py                      # Module 2: Statistical EDA & Visualization chart generator
│
├── sql/
│   ├── 01_sales_analysis.sql                # SQL: Revenue, ASP, monthly trends, category sales
│   ├── 02_product_analysis.sql              # SQL: Top brands, condition demand, size breakdown
│   ├── 03_inventory_analysis.sql            # SQL: Available vs sold, slow-moving items, status transitions
│   └── 04_pricing_analysis.sql              # SQL: Price range performance, discount depth vs STR, clearance candidates
│
├── reports/
│   ├── data_quality_report.csv              # Data quality audit report
│   ├── insights.md                          # Evidence-based business insights & strategic recommendations
│   └── figures/                             # High-resolution rendered EDA charts (6 figures)
│       ├── 01_sales_by_category.png
│       ├── 02_top_15_brands.png
│       ├── 03_price_distribution.png
│       ├── 04_discount_vs_sellthrough.png
│       ├── 05_condition_performance.png
│       └── 06_inventory_velocity.png
│
├── README.md                                # Master Project Documentation
└── requirements.txt                         # Python dependencies
```

---

## 5. Dataset Profile & Data Cleaning Methodology

### Raw Datasets Overview

| Dataset Name | Total Rows | Columns | Verified Rows | Inactive/Unavailable Rows | Scraping Window | Delimiter |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `Thrift_Store_A_English.csv` | 108,030 | 12 | 56,661 | 51,369 (47.55%) | Nov 13 – Nov 15, 2018 | `;` |
| `Thrift_Store_B_English.csv` | 91,483 | 22 | 60,295 | 31,188 (34.09%) | Nov 18 – Nov 21, 2018 | `;` |
| `Thrift_Store_C_English.csv` | 1,920 | 12 | 1,920 | 0 (0.00%) | Nov 17, 2018 | `;` |

### Cleaning Decisions (Problem → Decision → Reason)

1. **`Verification_Status == 'Page unavailable'`**:
   * *Problem:* Inactive page URLs scraped during crawl contain missing values across all product features.
   * *Decision:* Filter out `Page unavailable` records to establish a master catalog of **83,054 unique verified product listings**.
   * *Reason:* Prevents skewing summary statistics with empty rows while retaining technical scrape audit records in `data_quality_report.csv`.
2. **Monetary Price Parsing**:
   * *Problem:* Prices in Dataset A were formatted as strings with currency prefixes (`"R$ 320,00"`), thousand dots, and decimal commas.
   * *Decision:* Regex clean string values, remove `"R$"`/`"POR:"`, strip dots, convert commas to decimal dots, and coerce to `float64`.
   * *Reason:* Standardizes monetary fields across all three datasets for quantitative analytics.
3. **Categorical Normalization**:
   * *Problem:* Brands, conditions, and sizes contained casing inconsistencies and unbranded variants (`sem marca`, `sem etiqueta`).
   * *Decision:* Standardize text to title-case and consolidate unbranded variants into `"Unbranded / No Tag"`. Extract apparel categories (`Dresses & Skirts`, `Tops & Shirts`, `Jackets & Outerwear`, `Pants & Jeans`, `Footwear`, `Bags & Accessories`, `Shorts`, `Swimwear & Lingerie`) using regex pattern matching across titles, descriptions, and keywords.

---

## 6. Key Derived Metric Formulas

$$\text{Discount Amount (R\$)} = \text{Original Price (MSRP)} - \text{Discounted Price}$$

$$\text{Discount Percentage (\%)} = \left( \frac{\text{Discount Amount}}{\text{Original Price}} \right) \times 100$$

$$\text{Sell-Through Rate (STR \%)} = \left( \frac{\text{Units Sold}}{\text{Total Listings}} \right) \times 100$$

$$\text{Average Selling Price (ASP R\$)} = \frac{\sum \text{Discounted Price of Sold Units}}{\text{Total Units Sold}}$$

---

## 7. Executive KPI Summary

| Key Performance Indicator | Calculated Value | Business Context |
| :--- | :---: | :--- |
| **Total Unique Verified Listings** | **83,054** | Master catalog across all scrapes |
| **Total Units Sold** | **50,595** | 60.92% overall catalog sell-through rate |
| **Total Available Inventory** | **32,444** | 39.06% active unsold listings |
| **Total Observed Revenue** | **R\$ 3,074,207.19** | Total sales value generated |
| **Total Potential Catalog Value** | **R\$ 5,773,340.63** | Gross value of all listings |
| **Average Selling Price (ASP)** | **R\$ 60.76** | Mean price per sold item |
| **Median Selling Price** | **R\$ 31.00** | Reflects strong low-tier volume |
| **Average Discount Depth** | **68.03%** | Average markdown off MSRP |
| **Total Buyer Savings** | **R\$ 7,391,744.88** | Total discount value delivered to buyers |

---

## 8. Summary of Business Insights & Recommendations

### Key Insights
1. **Price Tier Sensitivity:** 64.89% of items priced `< R$ 50` sell successfully. Sell-through drops sharply to 41.43% for items priced `R$ 200–500`.
2. **Category Leadership:** **Dresses & Skirts** (R\$ 1.13M revenue) and **Tops & Shirts** (R\$ 575K revenue) drive over 55% of total sales revenue.
3. **Discount Diminishing Returns:** Items discounted 0–20% achieve an 82.25% STR, whereas items discounted >80% achieve only a 59.53% STR. Deep discounts on undesirable items do not drive sales velocity.
4. **High Re-Listing Friction:** 22.9% of items tracked across 5–8 days transitioned from `Sold` back to `Available`, indicating checkout payment defaults or order cancellations.

### Strategic Recommendations
1. **Sourcing Strategy:** Focus 50%+ of procurement budget on **Dresses & Skirts**, **Tops & Shirts**, and curated **Vintage** items (which convert at 79.17% STR).
2. **Pricing & Discount Rule:** Cap standard promotional discounts at 60% off MSRP. Replace permanent >80% discounts with time-based clearance bundling.
3. **Fulfillment Optimization:** Implement instant payment pre-authorization to reduce the 22.9% cancellation/re-listing rate.

---

## 9. Analytical Limitations

1. **No Customer Identifiers:** The dataset contains no `Customer_ID`, `Order_ID`, or location data. Customer retention, repeat purchase rate, and LTV cannot be calculated.
2. **No Acquisition Cost:** Product acquisition cost (`Cost_Price`) is not recorded. Profitability analysis measures MSRP discount realization rather than net accounting gross profit.
3. **Scrape Window Snapshots:** Data represents discrete web scrape timestamps rather than continuous live POS transaction feeds.

---

## 10. How to Run the Project

### Prerequisites
- Python 3.10+
- Dependencies: `pandas`, `numpy`, `matplotlib`, `seaborn`, `sqlite3`

### Step 1: Run Data Preprocessing (Module 1)
```bash
python src/feature_engineering.py
```
*Outputs: `data/processed/thrift_store_cleaned.csv`, `data/processed/product_status_transitions.csv`, `reports/data_quality_report.csv`*

### Step 2: Run Exploratory Data Analysis (Module 2)
```bash
python src/eda_analysis.py
```
*Outputs: Statistical summary tables and 6 rendered chart images in `reports/figures/`*

### Step 3: Execute SQL Queries against Database
```bash
python -c "
import pandas as pd, sqlite3, glob
conn = sqlite3.connect(':memory:')
pd.read_csv('data/processed/thrift_store_cleaned.csv', low_memory=False).to_sql('thrift_store_cleaned', conn, index=False)
for f in sorted(glob.glob('sql/*.sql')):
    print('Executing:', f)
    with open(f, 'r') as qf:
        for stmt in qf.read().split(';'):
            if stmt.strip() and not stmt.strip().startswith('--'):
                print(pd.read_sql_query(stmt, conn).head(5))
"
```
