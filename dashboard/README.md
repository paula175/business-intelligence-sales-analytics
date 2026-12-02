
# Power BI Dashboard

## 1. Overview

The Sales Analytics Dashboard is the final interactive
Business Intelligence component of the project.

It will present retail sales data and statistical results
through interactive visualizations in Power BI.

## 2. Technologies

- Power BI Desktop
- DAX (Data Analysis Expressions)
- CSV data sources

## 3. Input Data

The dashboard will use:

- data/processed/sales_orders_cleaned.csv
- results/descriptive_statistics.csv
- results/correlation_analysis.csv
- results/category_analysis.csv
- results/regional_analysis.csv
- results/monthly_sales.csv

Statistical result files will be imported where required.

### Processed Dataset Availability

The processed dataset has been generated and validated.

- Records: 10,000.
- Columns: 19.
- Missing or blank values: 0.
- Duplicate records: 0.
- Financial inconsistencies: 0.
- Data retention: 100%.
- Preserved negative profit records: 853.

The shared schema, Power BI data types and CSV import
requirements are documented in data/README.md.

Use UTF-8 encoding, comma delimiter, period decimal
separator and YYYY-MM-DD date format.

Statistical result files are pending implementation.

## 4. Dashboard Requirements

The dashboard will include:

- Total sales and profit indicators.
- Descriptive statistical indicators.
- Sales and profit by category.
- Sales and profit by region.
- Product-level analysis.
- Sales trends over time.
- Sales growth analysis.
- Visualization of the relationship between sales and profit.
- Interactive charts and tables.
- Interactive filters.
- Dynamic calculations using DAX.

## 5. Data Modelling

The dashboard development will include:

- Importing the processed dataset.
- Importing relevant statistical results.
- Configuring data types.
- Establishing necessary data relationships.
- Creating DAX measures.
- Configuring interactive visualizations and filters.

The final data model will be documented during implementation.

## 6. Directory Structure

- sales_dashboard.pbix - Final Power BI dashboard.
- dax_measures.txt - DAX formulas used in the dashboard.
- screenshots/ - Screenshots of the implementation.
- README.md - Dashboard documentation.

## 7. Testing and Validation

The dashboard must be tested for:

- Correct data import.
- Correct KPI calculations.
- Correct DAX calculations.
- Correct chart and table values.
- Interactive filter functionality.
- Consistency between selected Python and Power BI results.

### Verified Reference Values

The following values were independently verified
using Python and the processed dataset.

| Metric | Expected result |
|---|---:|
| Total sales | 9,998,409.55 |
| Total cost | 7,677,550.59 |
| Total profit | 2,320,858.96 |
| Total quantity | 47,050 |
| Total orders | 10,000 |
| Unique customers | 800 |
| Negative profit records | 853 |

These reference values apply to the complete dataset
without active filters.

Power BI results must be compared with these values
after configuring the correct data types.

Negative profit records must not be excluded.

## 8. Responsibility

Owner: Lyubi

Development branch:
feature/power-bi-dashboard

Responsibilities:

- Power BI setup.
- Data import and modelling.
- KPI and DAX implementation.
- Interactive visualization.
- Dashboard design.
- Testing and validation.
- Technical documentation.

Individual documentation will be stored in docs/lyubi/.

## 9. Collaboration Rules

- Use the agreed processed dataset schema.
- Coordinate data changes with Paula and Nadeto.
- Store DAX formulas in dax_measures.txt.
- Use relative or configurable data source paths where possible.
- Document data source configuration.
- Avoid simultaneous editing of the PBIX file.
- Submit completed changes through a Pull Request.

## 10. Current Status

- Shared dataset schema: defined.
- ETL implementation: completed.
- Processed dataset generation: completed.
- Processed dataset validation: completed.
- ETL reproducibility verification: completed.
- Financial reference values: verified.
- Data processing tests: completed (29/29 passed).
- Final data processing integration into main: pending.
- Statistical analysis implementation: pending.
- Power BI dashboard implementation: pending.

Dashboard development will begin after the data
processing branch is reviewed and merged into main.
