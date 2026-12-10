# E-Commerce Data Warehouse and Analytics

## Project Overview

This project focuses on building an end-to-end E-Commerce Data Warehouse using the Olist e-commerce dataset. It involves data cleaning, ETL processing, dimensional data modeling, SQL-based business analysis, and interactive dashboard development.

The goal is to transform raw e-commerce data into meaningful business insights that help understand sales performance, customer activity, product trends, seller performance, and payment methods.

## Technologies Used

- **Programming:** Python
- **Data Processing:** Pandas, NumPy
- **Database:** MySQL
- **Query Language:** SQL
- **Data Visualization:** Microsoft Power BI
- **Version Control:** Git and GitHub

## Project Architecture

1. Data Collection – Working with the Olist e-commerce dataset.
2. Data Cleaning – Cleaning and preparing datasets using Python.
3. ETL Processing – Extracting, transforming, and loading data into MySQL.
4. Data Warehousing – Designing a dimensional model with fact and dimension tables.
5. SQL Analysis – Creating queries and views to analyze business performance.
6. Dashboard Development – Building interactive Power BI visualizations.

## Data Warehouse Design

The project uses a dimensional data model.

### Dimension Tables
- `dim_customer`
- `dim_product`
- `dim_date`
- `dim_payment`
- `dim_seller`

### Fact Tables
- `fact_sales`
- `fact_payments`

## Key Business Analysis

The project analyzes:

- Total sales revenue
- Total number of orders
- Total products sold
- Monthly sales trends
- Top-performing products
- Top-performing sellers
- Payment method distribution

## Project Results

The ETL process successfully loaded the following records:

| Metric | Records |
|---|---:|
| Customers | 99,441 |
| Sellers | 3,095 |
| Payment Types | 5 |
| Date Records | 634 |
| Payment Records | 103,886 |
| Sales Records | 112,650 |

**Total Product Sales Value:** R$ 13,591,643.70

## SQL Views

The following SQL views were created for business analysis:

- `vw_sales_summary`
- `vw_monthly_sales`
- `vw_top_products`
- `vw_seller_performance`
- `vw_payment_analysis`

## Project Folder Structure

```text
Ecommerce-Data-Warehouse/
│
├── data/
│   ├── clean_customers.csv
│   ├── clean_order_items.csv
│   ├── clean_orders.csv
│   ├── clean_payments.csv
│   ├── clean_products.csv
│   ├── clean_reviews.csv
│   └── clean_sellers.csv
│
├── scripts/
│   ├── clean_data.py
│   ├── explore_all_data.py
│   ├── load_data.py
│   ├── load_dates.py
│   ├── load_fact_payments.py
│   ├── load_fact_sales.py
│   ├── load_payments.py
│   ├── load_products.py
│   ├── load_sellers.py
│   ├── read_data.py
│   └── relationships.py
│
├── sql/
│   ├── business_analysis.sql
│   ├── business_views.sql
│   └── star_schema.sql
│
├── .gitignore
└── README.md
```

## How to Run the Project

1. Clone this repository:

```bash
git clone https://github.com/rakshadharanika/Ecommerce-Data-Warehouse-.git
```

2. Open the project folder:

```bash
cd Ecommerce-Data-Warehouse-
```

3. Create and activate a Python virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

4. Install the required libraries:

```bash
pip install pandas numpy sqlalchemy pymysql
```

5. Create the MySQL database:

```sql
CREATE DATABASE ecommerce_dw;
```

6. Execute the SQL schema file and configure your MySQL connection in the Python scripts.

7. Run the Python ETL scripts in the required order to load the data into MySQL.

8. Execute the business analysis queries and connect Power BI to the database views.

**Note:** Configure your own database credentials securely. Do not upload passwords or `.env` files to GitHub.

## Dataset

The project uses the Olist Brazilian E-Commerce Public Dataset.

The dataset contains information about customers, orders, products, sellers, payments, and reviews.

## Author

**Raksha Dharanika V**

GitHub: https://github.com/rakshadharanika

LinkedIn: https://www.linkedin.com/in/raksha-dharanika/
