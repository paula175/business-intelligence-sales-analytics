
# Business Intelligence – Sales Analytics

## 1. Project Overview

University project – Topic 17:
Business Intelligence – Reporting Tools and Examples.

The project focuses on statistical analysis and interactive
visualization of retail sales data using Python and Power BI.

## 2. Project Objectives

- Import and preprocess sales data.
- Validate and clean the dataset.
- Calculate descriptive statistical indicators.
- Perform correlation, comparative and time-series analysis.
- Compare selected Python and Power BI calculations.
- Develop an interactive Power BI dashboard.
- Document the implementation and experimental results.

## 3. Technologies

- Python
- Pandas
- NumPy
- SciPy
- Pytest
- Power BI Desktop
- DAX
- CSV
- Git and GitHub

## 4. Dataset

The selected dataset is DataBrighten Sample Sales Data
(Sales Orders, 10,000 rows, seed 42).

It contains 10,000 synthetic retail sales records
and 19 columns covering the period 2023-2024.

- Source: DataBrighten
- License: CC0
- Format: CSV
- Original dataset: data/raw/sales_orders_raw.csv
- Processed dataset: data/processed/sales_orders_cleaned.csv

Source URL:
https://databrighten.com/datasets/sales-orders/

The dataset represents fictional retail operations.
The analytical results demonstrate Business Intelligence
methods rather than the performance of a real company.

The dataset structure, source, license and preprocessing
steps are documented in data/README.md.


## 5. Team Responsibilities

| Team Member | Responsibility | Branch |
|---|---|---|
| Paula | Data processing and preparation | feature/data-processing |
| Nadeto | Statistical analysis and experiments | feature/statistical-analysis |
| Lyubi | Power BI dashboard and visualization | feature/power-bi-dashboard |

Each team member is responsible for implementing, testing
and documenting their own module.

## 6. Project Structure

- data/raw/ - Original dataset.
- data/processed/ - Cleaned and processed dataset.
- src/ - Python source code.
- results/ - Statistical and experimental results.
- dashboard/ - Power BI dashboard and DAX measures.
- dashboard/screenshots/ - Dashboard screenshots.
- tests/ - Automated Python tests.
- docs/paula/ - Data processing documentation.
- docs/nadeto/ - Statistical analysis documentation.
- docs/lyubi/ - Power BI documentation.
- docs/final/ - Final project documentation.

## 7. Git Workflow

The main branch contains the shared and stable project version.

Development branches:

- feature/data-processing
- feature/statistical-analysis
- feature/power-bi-dashboard

Workflow:

1. Work on the assigned feature branch.
2. Commit changes with descriptive commit messages.
3. Push changes to GitHub.
4. Create a Pull Request when changes are ready.
5. Review and test changes before merging into main.
6. Synchronize feature branches with main when necessary.

The Power BI file is maintained by the dashboard owner
to avoid conflicting binary file changes.

## 8. Required Documentation

### Part 1 - Theoretical and Practical Development

- 1.1. Introduction: idea, terminology, approaches and methods.
- 1.2. Theory: algorithms and data processing tools.
- 1.3. Example: problem, dataset, preprocessing and modelling.
- 1.4. Experiments: results, analysis, findings and conclusion.

### Part 2 - Source Code

- Data processing code.
- Statistical analysis code.
- DAX measures.

### Part 3 - Data

- Original dataset.
- Processed dataset.
- Dataset source and description.

## 9. Planned Experiments

1. Descriptive statistical analysis.
2. Correlation analysis.
3. Comparative analysis by category and region.
4. Time-series analysis of sales.
5. Comparison of Python and Power BI calculations.

## 10. Final Deliverables

- Original and processed datasets.
- Python source code.
- Automated tests.
- Statistical and experimental results.
- Interactive Power BI dashboard.
- DAX measures.
- Final project report.
- Project presentation.

## 11. Project Status

Initial repository structure prepared.
Dataset selected and original CSV verified locally.
Data processing implementation is pending.

## 12. Data and Security

Do not commit passwords, credentials, private information
or datasets without appropriate redistribution permissions.
