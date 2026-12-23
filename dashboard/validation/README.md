# Sales report validation

Open dashboard/sales_dashboard.pbix. Run validate_model.dax in a new DAX query
tab. The query reads the existing model without redefining measures. Expect
95 rows covering 25 measures. Failures sort first. Copy results with headers
to dashboard/validation/model_results.tsv for the report. Record observed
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

## Evidence

Capture the final report canvas on each unfiltered page and one filtered view.
Use dashboard/screenshots/01-overview.png, 02-products-regions.png,
03-time-analysis.png, 04-statistics.png and 05-filtered-products.png.
Leave all filters cleared and Overview selected when closing the report.
