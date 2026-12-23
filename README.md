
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

## 9. Experiments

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

### Completed

- Repository structure and team development workflow.
- Dataset selection, licensing and source verification.
- Python environment setup and dependency configuration.
- Initial data quality analysis.
- Shared data schema and processing specification.
- Automated ETL pipeline implementation.
- Processed dataset generation and validation.
- ETL reproducibility verification using SHA-256.
- Automated data processing test suite: 29 tests passed.
- Data processing source code review and regression checks.
- Repository synchronization and dataset integrity verification.

### Verified Data Processing Results

| Metric | Result |
|---|---:|
| Original records | 10,000 |
| Processed records | 10,000 |
| Dataset columns | 19 |
| Removed records | 0 |
| Data retention | 100% |
| Missing or blank values | 0 |
| Duplicate records | 0 |
| Financial inconsistencies | 0 |
| Preserved negative profit records | 853 |

### Generate the Processed Dataset

From the project root, using the configured Python environment:

```bash
python -m src.data_processing
```

The pipeline validates and processes the original dataset,
generates the cleaned CSV and displays a detailed processing report.

Repeated execution with the same input and verified environment
produces an identical output file.

### Run Automated Tests

```bash
python -m pytest -q
```

Verified result: 61 Python tests passed (29 data processing, 32 statistical analysis).

### Power BI report and validation

Open [sales_dashboard.pbix](dashboard/sales_dashboard.pbix) in Power BI Desktop.
Set Year, Region and Category to All for the full 2023–2024 comparison.
See the [dashboard guide](dashboard/README.md) for refresh instructions.

- [Statistical results](results/) include five CSV files.
- [Power BI implementation](docs/lyubi/power_bi_specification.md) covers
  the model, four report pages and selected DAX measures.
- [Validation results](dashboard/validation/model_result.tsv) record 95
  successful numerical checks across 25 measures. See the [test procedure](dashboard/validation/README.md)
  for separate interaction tests.

### Remaining team work

Complete the statistical sections in the [shared report](docs/final/project_report.docx),
review the joint conclusion and prepare the presentation.

## 12. Data and Security

Do not commit passwords, credentials, private information
or datasets without appropriate redistribution permissions.
