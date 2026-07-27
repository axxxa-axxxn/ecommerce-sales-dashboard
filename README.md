# E-commerce Sales Dashboard (CLI)

A menu-driven **Python + Pandas** application for analyzing e-commerce sales data. The project provides business insights such as revenue, profit, category-wise sales, customer analysis, monthly trends, and report generation.

---

## Features

- Load Sales Dataset
- Dataset Summary
- Top Selling Products
- Revenue Analysis
- Profit Analysis
- Category-wise Sales
- Monthly Sales Trends
- Customer Analysis
- Export Sales Report (CSV)

---

## Project Structure

```
Ecommerce_Sales_Dashboard/
│
├── sales_data.csv
├── exported_report.csv
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Technologies Used

- Python
- Pandas

---

## Installation

Install the required package:

```bash
pip install -r requirements.txt
```

---

## Run the Project

```bash
python main.py
```

---

## Menu

```
====================================================
      E-COMMERCE SALES DASHBOARD
====================================================

1. Dataset Summary
2. Top Selling Products
3. Revenue Analysis
4. Profit Analysis
5. Category-wise Sales
6. Monthly Sales Trends
7. Customer Analysis
8. Export Sales Report
9. Exit
```

---

## Pandas Concepts Used

- read_csv()
- describe()
- head()
- tail()
- groupby()
- agg()
- sum()
- mean()
- max()
- min()
- sort_values()
- nlargest()
- idxmax()
- idxmin()
- nunique()
- to_datetime()
- to_csv()

---

## Output

The application generates:

- exported_report.csv

which contains category-wise:

- Orders
- Quantity
- Revenue
- Profit

---

## Author

Developed using **Python** and **Pandas** for learning Data Analysis and CLI application development.