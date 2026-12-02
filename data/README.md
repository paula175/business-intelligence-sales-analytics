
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

Contains the validated and transformed dataset.

File:
- sales_orders_cleaned.csv

- Number of records: 10,000
- Number of columns: 19
- File size: 1,623,073 bytes

SHA-256 checksum:

de87cd2051be006eca73d21ed60d2002b029497100f8d9ea8f33416ba3fe2a82

This dataset is the shared input for the statistical
analysis module and the Power BI dashboard.

## 4. Data Processing

The implemented ETL module is located at:

src/data_processing.py

The pipeline performs:

1. Dataset loading and required column validation.
2. Initial data quality analysis.
3. Missing value handling and text normalization.
4. Duplicate removal and order identifier validation.
5. Date conversion and validation.
6. Numeric data type conversion.
7. Numeric constraint validation.
8. Financial consistency validation.
9. Categorical and customer relationship validation.
10. Final data quality analysis.
11. Processed dataset export.

Valid negative profit values are preserved,
as they represent sales resulting in a loss.

The original dataset is not modified.

Detailed processing rules are documented in:

docs/paula/data_processing_specification.md

### Generate the Processed Dataset

From the project root, using the configured Python
virtual environment, execute:

```bash
python -m src.data_processing
```

The module generates:

data/processed/sales_orders_cleaned.csv

A detailed processing report is displayed in the terminal.

## 5. Shared Dataset Schema

The processed dataset preserves all 19 original columns
in their original order.

| Column | Description | Python type | Power BI type |
|---|---|---|---|
| order_id | Order identifier | string | Text |
| order_date | Order date | datetime64 | Date |
| ship_date | Shipping date | datetime64 | Date |
| ship_mode | Shipping method | string | Text |
| customer_id | Synthetic customer identifier | string | Text |
| customer_name | Fictional customer name | string | Text |
| segment | Customer segment | string | Text |
| region | Sales region | string | Text |
| state | State | string | Text |
| city | City | string | Text |
| category | Product category | string | Text |
| sub_category | Product subcategory | string | Text |
| product_name | Product name | string | Text |
| quantity | Quantity sold | int64 | Whole number |
| unit_price | Unit price | float64 | Fixed decimal number |
| discount | Discount rate | float64 | Decimal number |
| sales | Sales revenue | float64 | Fixed decimal number |
| cost | Cost of goods | float64 | Fixed decimal number |
| profit | Profit or loss | float64 | Fixed decimal number |

### CSV Format

- Encoding: UTF-8.
- Delimiter: comma.
- Decimal separator: period.
- Date format: YYYY-MM-DD.
- Header row: included.
- DataFrame index: excluded.
- Line endings: LF.

CSV files do not store explicit data type metadata.
Each analytical module must apply the appropriate
data types during import.

Discount values are represented as decimal fractions.
For example, 0.20 represents a 20% discount.

Changes to the shared schema must be coordinated
between all team members.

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
- Use the processed dataset for statistical analysis and visualization.

## 9. Dataset Limitations

The dataset is synthetic.

Experimental results demonstrate analytical methods
and must not be interpreted as evidence about the
performance of a real retail company.

Data quality findings must be based on actual
inspection and validation results.

The original dataset contains no detected invalid
records under the implemented validation rules.

Therefore, controlled test datasets are used to
demonstrate invalid input handling without modifying
the original dataset.

## 10. Current Status

- Dataset selection: completed.
- Source and license documentation: completed.
- Original dataset downloaded: completed.
- Original dataset checksum verification: completed.
- Detailed data quality analysis: completed.
- Shared data schema definition: completed.
- Data processing implementation: completed.
- Processed dataset generation: completed.
- Processed dataset validation: completed.
- Financial consistency verification: completed.
- ETL reproducibility verification: completed.
- Automated data processing test suite: completed (29/29 passed).
- Source code review and regression checks: completed.
- Repository synchronization and dataset integrity verification: completed.

## 11. Verified Data Quality Results

| Metric | Original | Processed |
|---|---:|---:|
| Records | 10,000 | 10,000 |
| Columns | 19 | 19 |
| Data cells | 190,000 | 190,000 |
| Missing values | 0 | 0 |
| Blank values | 0 | 0 |
| Duplicate rows | 0 | 0 |
| Duplicate order IDs | 0 | 0 |
| Unique order IDs | 10,000 | 10,000 |
| Unique customer IDs | 800 | 800 |
| Negative profit records | 853 | 853 |

Additional validation results:

- Invalid dates: 0.
- Shipping dates before order dates: 0.
- Invalid numeric values: 0.
- Numeric constraint violations: 0.
- Financial inconsistencies: 0.
- Categorical relationship conflicts: 0.
- Customer relationship conflicts: 0.
- Removed records: 0.
- Data retention: 100%.

All original data values were preserved within
the verified numeric comparison tolerance of 1e-9.

## 12. Financial Reference Values

The following values were independently calculated
from both the original and processed datasets.

| Metric | Original | Processed |
|---|---:|---:|
| Total sales | 9,998,409.55 | 9,998,409.55 |
| Total cost | 7,677,550.59 | 7,677,550.59 |
| Total profit | 2,320,858.96 | 2,320,858.96 |
| Total quantity | 47,050 | 47,050 |
| Negative profit records | 853 | 853 |

These values serve as reference indicators for
validating Python and Power BI calculations.

Financial validation formulas:

- sales = quantity * unit_price * (1 - discount)
- profit = sales - cost

Validation tolerance: 0.01, with a floating-point
allowance of 1e-9.

Verified maximum deviations:

- Sales: 0.005000000000109139.
- Profit: 2.7284841053187847e-12.
- Inconsistent sales records: 0.
- Inconsistent profit records: 0.

## 13. ETL Reproducibility

The complete ETL pipeline was executed twice using
the same original dataset and Python environment.

The SHA-256 checksums of the generated CSV files
were compared and matched exactly.

Verified output SHA-256:

de87cd2051be006eca73d21ed60d2002b029497100f8d9ea8f33416ba3fe2a82

This confirms byte-level reproducibility under
the verified execution conditions.

Verified environment:

- Python: 3.13.3
- Pandas: 3.1.2
- NumPy: 2.5.5
- SciPy: 1.18.1
- Pytest: 9.2.0

Project dependencies are specified in requirements.txt.

Verification date: 2026-12-02.
