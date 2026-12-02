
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

Dashboard implementation is pending.
