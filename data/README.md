# Dataset Documentation

## 1. Dataset Overview

The selected dataset is DataBrighten Sample Sales Data
(Sales Orders, 10,000 rows, seed 42).

It contains synthetic retail sales information,
including orders, products, categories, sales, costs,
profit, quantities, discounts, regions and dates.

The dataset represents fictional retail operations
and is intended for analytical and educational use.

## 2. Dataset Source

- Dataset name: DataBrighten Sample Sales Data
- Dataset version: 10,000 rows, seed 42
- Source: DataBrighten
- Source URL: https://databrighten.com/datasets/sales-orders/
- License: CC0
- License information: https://databrighten.com/sources/
- File format: CSV
- Original filename: sales-orders-10000.csv
- Repository filename: sales_orders_raw.csv
- Download date: 2026-12-02
- Number of records: 10,000
- Number of columns: 19
- Order period: 2023-2024
- File size: 1,612,167 bytes

SHA-256 checksum:

6f9713691c0c83bb4021aa553ee25b776780d5f01c3c1b885f190fc5f1d06da2

According to the source, the synthetic dataset is
released under CC0, allowing reuse, modification
and redistribution.

## 3. Directory Structure

### raw/

Contains the original dataset.

File:
- sales_orders_raw.csv

The original dataset must remain unchanged after import.

### processed/

Contains the cleaned and transformed dataset.

Expected file:
- sales_orders_cleaned.csv

This dataset will be used by the statistical analysis
module and the Power BI dashboard.

## 4. Data Processing

The data processing module will perform:

- Dataset loading and structure inspection.
- Required column validation.
- Missing value detection.
- Duplicate record detection.
- Invalid record detection.
- Data type conversion.
- Date format standardization.
- Data cleaning and transformation.
- Financial consistency validation.
- Data quality comparison before and after processing.
- Export of the processed dataset.

Valid negative profit values must be preserved,
as they represent sales resulting in a loss.

## 5. Original Dataset Schema

| Column | Description |
|---|---|
| order_id | Order identifier |
| order_date | Order date |
| ship_date | Shipping date |
| ship_mode | Shipping method |
| customer_id | Synthetic customer identifier |
| customer_name | Fictional customer name |
| segment | Customer segment |
| region | Sales region |
| state | State |
| city | City |
| category | Product category |
| sub_category | Product subcategory |
| product_name | Product name |
| quantity | Quantity sold |
| unit_price | Unit price |
| discount | Discount rate |
| sales | Sales revenue |
| cost | Cost of goods |
| profit | Profit or loss |

The final processed schema, data types and validation
rules will be documented after detailed data inspection.

The shared schema must be agreed upon before parallel
module development.

## 6. Data Flow

1. Original dataset: data/raw/sales_orders_raw.csv
2. Processing module: src/data_processing.py
3. Processed dataset: data/processed/sales_orders_cleaned.csv
4. Statistical analysis: src/statistical_analysis.py
5. Statistical results: results/
6. Power BI dashboard: dashboard/sales_dashboard.pbix

## 7. Responsibilities

Paula:
- Dataset selection and documentation.
- Data processing and validation.
- Processed dataset generation.
- Data processing tests.

Nadeto:
- Statistical analysis of the processed dataset.
- Statistical result generation.

Lyubi:
- Import and modelling of the processed dataset.
- Power BI visualization.

## 8. Data Management Rules

- Do not manually modify the original dataset.
- Generate processed data through the Python module.
- Coordinate changes to the shared dataset schema.
- Preserve the original dataset checksum.
- Document the dataset source and license.
- Do not publish private or sensitive personal information.
- Do not artificially introduce errors into the original dataset.
- Use separate test data to verify invalid input handling.

## 9. Dataset Limitations

The dataset is synthetic.

Experimental results demonstrate analytical methods
and must not be interpreted as evidence about the
performance of a real retail company.

Data quality findings must be based on actual
inspection and validation results.

## 10. Current Status

- Dataset selection: completed.
- Source and license documentation: completed.
- Original dataset downloaded: completed.
- Original dataset checksum verification: completed.
- Detailed data quality analysis: pending.
- Data processing implementation: pending.
- Processed dataset generation: pending.
- Automated testing: pending.
