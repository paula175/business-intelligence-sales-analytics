
# Dataset Documentation

## 1. Dataset Overview

The planned dataset for this project is Sample Superstore.

It contains retail sales information, including orders,
products, categories, sales, profit, quantities,
discounts, regions and dates.

## 2. Dataset Source

- Dataset name: Sample Superstore
- Source: To be confirmed
- Source URL: To be confirmed
- Redistribution permissions: To be verified
- File format: CSV

## 3. Directory Structure

### raw/

Contains the original dataset.

Expected file:
- superstore_raw.csv

The original dataset must remain unchanged after import.

### processed/

Contains the cleaned and transformed dataset.

Expected file:
- superstore_cleaned.csv

This dataset will be used by the statistical analysis
module and the Power BI dashboard.

## 4. Data Processing

The data processing module will perform:

- Dataset loading and structure inspection.
- Missing value detection.
- Duplicate record detection.
- Invalid record detection.
- Data type conversion.
- Date format standardization.
- Data cleaning and transformation.
- Data quality comparison before and after processing.
- Export of the processed dataset.

## 5. Dataset Schema

The final column names, data types and validation rules
will be documented after the dataset has been selected
and inspected.

The shared schema must be agreed upon before parallel
module development.

## 6. Data Flow

1. Original dataset: data/raw/superstore_raw.csv
2. Processing module: src/data_processing.py
3. Processed dataset: data/processed/superstore_cleaned.csv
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
- Verify redistribution permissions before uploading data.
- Do not publish private or sensitive personal information.

## 9. Current Status

Dataset selection and implementation are pending.
