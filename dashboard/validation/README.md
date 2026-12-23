# Sales report validation

Open dashboard/sales_dashboard.pbix. Run validate_model.dax in a new DAX query
tab. The query reads the existing model without redefining measures. Expect
95 rows covering 25 measures. Failures sort first. Copy results with headers
to dashboard/validation/model_result.tsv for the report. Record observed
values before investigating differences. Do not overwrite model measures.

## Reference data

Python calculations use the 10,000 rows of data/processed/sales_orders_cleaned.csv.
Monthly sales and changes use results/monthly_sales.csv. Compare ratios as
fractions, population statistics with ddof=0 and Pearson correlation per order.
Counts and ranks must match exactly. Other tolerances are 0.000001 for ratios
and correlation and 0.005 for remaining numbers. Blank and zero are distinct.
The first month has no previous-month growth. Recalculate reference values if
the dataset changes.

## Interaction checks

The DAX query does not operate the visual controls. Test these separately.

1. Clear the slicers. Overview should show a 23.21% margin. Products & regions
   should show 10,000 orders, 800 customers and 47,050 units.
2. On Overview select Year 2024, Region South, Category Technology. Expect
   a 22.83% margin, sales of 1,055,149.78 and profit of 240,887.63 before rounding.
3. Switch tabs without changing the selections. Verify all three selections
   follow you. Expect 408 orders, 317 customers and 1,892 units on Products &
   regions. Time analysis should show 2024 only.
4. Clear filters on Statistics. Verify Pearson r returns to 0.8664 and that
   the other tabs return to the original totals.

## Evidence at commit c8c276c

[model_result.tsv](model_result.tsv) contains 95 distinct checks for 25 measures.
All passed, including the blank January 2023 growth result. The largest absolute
difference was 0.000045 for Average Sales (tolerance 0.005).

- [Overview](../screenshots/01-overview.png), [products](../screenshots/02-products-regions.png),
  [time](../screenshots/03-time-analysis.png) and [statistics](../screenshots/04-statistics.png)
  show Year 2024 with all regions and categories.
- [Unfiltered overview](../screenshots/05-unfiltered-overview.png) covers both years.
- [Model](../screenshots/06-data-model.png) and [query output](../screenshots/07-validation.png)
  show the relationship and a sample of the validation results.

The South / Technology / 2024 calculation is covered by six DAX checks.
The screenshots do not demonstrate the three-filter interaction. Use the
manual procedure above to verify propagation and reset in Desktop.
