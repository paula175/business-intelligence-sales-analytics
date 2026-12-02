# Data Processing Specification

## 1. Purpose

This document defines the data quality requirements, processing rules,
validation criteria and shared data contract for the Business Intelligence
Sales Analytics project.

Status: Approved specification, implemented and verified on the original dataset. All 29 automated tests passed. Source code review and regression checks are completed. Repository synchronization and dataset integrity checks are completed.
Date: 2026-12-02.

## 2. Dataset

- Source: DataBrighten Sample Sales Data
- License: CC0
- Dataset version: 10,000 rows, seed 42
- Data type: Synthetic retail sales data
- Input: data/raw/sales_orders_raw.csv
- Output: data/processed/sales_orders_cleaned.csv
- Rows: 10000
- Columns: 19
- Total cells: 190000
- SHA-256: 6f9713691c0c83bb4021aa553ee25b776780d5f01c3c1b885f190fc5f1d06da2

## 3. Verified Environment

- Python: 3.13.3
- pandas: 3.1.2
- numpy: 2.5.5
- scipy: 1.18.1
- pytest: 9.2.0

## 4. Initial Data Quality Analysis

| Check | Observed result |
|---|---:|
| Total rows | 10000 |
| Total columns | 19 |
| Missing values | 0 |
| Blank text values | 0 |
| Duplicate rows | 0 |
| Duplicate order IDs | 0 |
| Unique order IDs | 10000 |
| Unique customer IDs | 800 |
| Customer IDs with inconsistent names | 0 |
| Invalid order dates | 0 |
| Invalid ship dates | 0 |
| Ship dates before order dates | 0 |
| Non-finite numeric values | 0 |
| Invalid quantities | 0 |
| Invalid unit prices | 0 |
| Invalid discounts | 0 |
| Negative sales | 0 |
| Negative costs | 0 |
| Negative profits (valid) | 853 |
| Sales inconsistencies | 0 |
| Profit inconsistencies | 0 |
| Values with surrounding whitespace | 0 |
| Subcategories with multiple categories | 0 |
| Products with multiple subcategories | 0 |

### Date ranges

- Order dates: 2023-01-01 to 2024-12-31
- Ship dates: 2023-01-02 to 2025-01-06

### Numeric ranges

| Column | Minimum | Maximum | Mean |
|---|---:|---:|---:|
| quantity | 1 | 14 | 4.705000 |
| unit_price | 3.01 | 2105.87 | 235.227594 |
| discount | 0 | 0.50 | 0.105675 |
| sales | 1.58 | 29482.18 | 999.840955 |
| cost | 2.02 | 22359.96 | 767.755059 |
| profit | -4226.95 | 7930.65 | 232.085896 |

### Categorical cardinality

| Column | Unique values |
|---|---:|
| ship_mode | 4 |
| segment | 3 |
| region | 4 |
| state | 29 |
| city | 40 |
| category | 3 |
| sub_category | 14 |
| product_name | 56 |

## 5. Processing and Validation Rules

1. Reject missing or unreadable input files.
2. Reject datasets with missing required columns.
3. Trim surrounding whitespace from text values.
4. Detect, report and remove rows containing missing or blank values.
5. Remove identical duplicate rows.
6. Reject conflicting records with duplicate order IDs.
7. Parse dates using the YYYY-MM-DD format.
8. Detect, report and remove rows with invalid dates.
9. Reject individual rows where ship_date precedes order_date.
10. Convert numeric columns to their required types.
11. Detect, report and remove invalid numeric records.
12. Validate financial consistency.
13. Preserve valid negative profits and extreme values.
14. Reject inconsistent product hierarchies.
15. Reject inconsistent customer ID and name mappings.
16. Reject empty results after processing.
17. Preserve the original input file.
18. Export validated records and report data quality metrics.

Record-level errors must be reported before removal.
Dataset-level conflicts must stop processing with a clear error.
No arbitrary financial values may be imputed.

## 6. Numeric Validation

- quantity: positive integer
- unit_price: strictly positive
- discount: between 0 and 1 inclusive
- sales: non-negative
- cost: non-negative
- profit: any finite numeric value

All numeric values must be finite.
Observed dataset maxima are not hard validation limits.

## 7. Financial Validation

Expected sales:

    sales = quantity * unit_price * (1 - discount)

Expected profit:

    profit = sales - cost

Maximum observed sales deviation: 0.005000000000109139
Maximum observed profit deviation: 2.7284841053187847e-12

Absolute financial tolerance: 0.01 monetary units,
with a small floating-point allowance.

Preserve valid source financial values without recalculation.

## 8. Shared Data Contract

The processed CSV must preserve the following 19 columns
in the specified order.

| Column | Python type | Power BI type |
|---|---|---|
| order_id | string | Text |
| order_date | datetime64 | Date |
| ship_date | datetime64 | Date |
| ship_mode | string | Text |
| customer_id | string | Text |
| customer_name | string | Text |
| segment | string | Text |
| region | string | Text |
| state | string | Text |
| city | string | Text |
| category | string | Text |
| sub_category | string | Text |
| product_name | string | Text |
| quantity | int64 | Whole number |
| unit_price | float64 | Fixed decimal number |
| discount | float64 | Decimal number |
| sales | float64 | Fixed decimal number |
| cost | float64 | Fixed decimal number |
| profit | float64 | Fixed decimal number |

### CSV export requirements

- Encoding: UTF-8
- Delimiter: comma
- Decimal separator: period
- Header: included
- DataFrame index: excluded
- Date format: YYYY-MM-DD
- Column order: preserved
- Line endings: LF

CSV does not store explicit data types.
Consumers must apply the documented types during import.

## 9. Verified Processing Results

The implemented ETL pipeline was executed and independently
validated against the original dataset.

| Metric | Verified result |
|---|---:|
| Input rows | 10000 |
| Output rows | 10000 |
| Removed rows | 0 |
| Data retention | 100% |
| Preserved negative profit records | 853 |
| Output columns | 19 |
| Missing or blank values | 0 |
| Duplicate rows | 0 |
| Financial inconsistencies | 0 |

All original data values were preserved within the verified
numeric comparison tolerance of 1e-9.

### Financial Reference Values

| Metric | Verified result |
|---|---:|
| Total sales | 9998409.55 |
| Total cost | 7677550.59 |
| Total profit | 2320858.96 |
| Total quantity | 47050 |

### Reproducibility

Two consecutive ETL executions produced identical CSV files
under the same verified execution conditions.

Processed CSV SHA-256:

de87cd2051be006eca73d21ed60d2002b029497100f8d9ea8f33416ba3fe2a82

The original dataset checksum remained unchanged.

Both CSV files are protected from Git line-ending conversion
through the repository .gitattributes configuration.

Detailed verification results are documented in data/README.md.

## 10. Team Integration

The processed CSV is the shared input for:

- Python statistical analysis
- Power BI data modeling
- DAX calculations
- Interactive dashboard visualizations
- Cross-validation of analytical results

Changes to the shared schema must be coordinated with the team.

## 11. Testing Strategy

Automated tests must cover valid and invalid input scenarios,
missing columns, missing values, duplicates, conflicting IDs,
invalid dates, invalid numeric values, financial inconsistencies,
valid negative profits, export and reproducibility.

Invalid test records must be created separately.
The original dataset must not be modified for testing.

### Verified Test Results

- Automated tests: 29 passed, 0 failed.
- Final regression test duration: 3.31 seconds.
- Original dataset processing: 10,000 records retained.
- Test command: python -m pytest -q.
- Verification date: 2026-12-02.

## 12. Limitations

The dataset is synthetic and contains no detected quality issues
under the initial validation checks.

Results demonstrate Business Intelligence methods and should
not be interpreted as findings about a real retail company.

## 13. Implementation Status

- Initial data analysis: completed.
- Processing specification: approved.
- Shared data contract: defined.
- Processing module: implemented.
- Manual functional and integration checks: completed.
- Processed CSV generation: completed.
- Processed CSV validation: completed.
- Financial reference values: verified.
- ETL reproducibility: verified.
- Original dataset integrity: verified.
- CSV line-ending protection: configured.
- Processed dataset staging checksum: verified.
- Project README documentation: updated.
- Automated tests: completed (29/29 passed).
- Source code review: completed.
- Final regression checks: completed.
- Repository synchronization and dataset integrity verification: completed.
- Individual course documentation: pending.
- Pull Request and merge into main: pending.

Implementation and dataset commits:

- 2347fe4 - Implement automated ETL pipeline and data validation.
- 5aaa063 - Add validated sales dataset and update project documentation.
- 3b80ee2 - Update data processing specification with verified results.
- 1783db3 - Add automated tests for data processing pipeline.

Verification date: 2026-12-02.
