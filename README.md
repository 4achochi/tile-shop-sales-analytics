# Tile Shop Sales & Business Analytics

A portfolio-ready analytics project for a fictional Kenyan tile retailer using **5,000 simulated sales transactions**. All monetary values are in Kenyan shillings (KES).

> **Data notice:** This is synthetic data created for learning and portfolio demonstration. It is not real customer or company data.

## Business problem
A tile shop owner wants to understand which products and branches drive revenue and gross profit, how customers pay, and what management should investigate.

## Questions answered
1. What are total net revenue, cost of goods and gross profit?
2. Which brands and tile types perform best?
3. Which branches contribute the most sales?
4. Which customer segments and payment methods are common?
5. How do sales change over time?

## Tools
Python, pandas, NumPy, Matplotlib, Streamlit and SQLite-compatible SQL.

## Project structure
```text
tile_shop_analytics/
├── data/tile_sales.csv
├── outputs/charts/
├── sql/analysis_queries.sql
├── src/analysis.py
├── src/dashboard.py
├── requirements.txt
└── README.md
```

## Run in VS Code (Windows)

1. Extract the ZIP and open the `tile_shop_analytics` folder in VS Code.
2. Select **Terminal → New Terminal**.
3. Create and activate a virtual environment:
   ```powershell
   py -m venv .venv
   .venv\Scripts\activate
   ```
4. Install dependencies:
   ```powershell
   python -m pip install -r requirements.txt
   ```
5. Run the analysis:
   ```powershell
   python src/analysis.py
   ```
6. Launch the interactive dashboard:
   ```powershell
   streamlit run src/dashboard.py
   ```

## Metric definitions
- Gross sales = quantity × unit selling price.
- Net revenue = gross sales after discounts.
- Cost of goods = quantity × unit cost.
- Gross profit = net revenue − cost of goods.
- Gross margin = gross profit ÷ net revenue.

Gross profit is **not net profit** because rent, salaries, transport, taxes and other operating expenses are not included.

## Dashboard Preview

The project includes an interactive Streamlit dashboard that allows users to explore tile shop performance across branches, products, brands and time periods.

### Dashboard Overview

![Tile Shop Analytics Dashboard](screenshots/dashboard_overview.png)

### Key Features

- Interactive sales and date filters
- Revenue and gross profit KPIs
- Monthly sales performance trends
- Branch-level performance comparisons
- Tile type and brand revenue analysis
- Latest transaction records

### Business Value

This project demonstrates how Python, SQL and data visualisation can transform retail transaction data into useful business insights for decision-making.

**Note:** The dataset is synthetic and was created for educational and portfolio demonstration purposes.


## GitHub description
`Python, SQL and Streamlit analysis of 5,000 simulated Kenyan tile-shop sales transactions, with business KPIs and an interactive dashboard.`

## Portfolio integrity
Clearly label the dataset as synthetic. Replace it with real business data only when you have permission.
