# Sales report setup

Use Power BI Desktop. Open the existing report if you already imported the orders.
Otherwise start with a blank report and import the orders once.

1. In Power Query, create a Text parameter named `SalesCsvPath` with the full
   path to `data/processed/sales_orders_cleaned.csv`. Change this parameter
   before refreshing on another computer.
2. Create a blank query named `SalesOrders` and replace its Advanced Editor
   contents with `queries/SalesOrders.pq`. Close & Apply. Check 10,000 rows
   and 19 columns. Import `theme.json` from the Themes menu.
3. In Modeling > New table, replace the whole formula with `queries/Calendar.dax`.
   Mark Calendar as a date table using Date. Sort Month by Month Number.
4. In Model view, ensure there is one active, single-direction relationship
   from Calendar[Date] (1) to SalesOrders[order_date] (*). Use Calendar for
   time filters and Year Month for monthly axes. Leave ship_date unrelated.
5. Paste all of `dax_measures.txt` into DAX query view. Run it before saving
   measures. Compare the three result sets below. Select Update model with
   changes to persist the 25 measures. Review any overwrite prompts first.
6. Format Profit Margin, Loss Rate, Average Discount, Monthly Growth, Yearly
   Growth and Category Sales Share as percentages with two decimal places.
   Keep the underlying ratios unchanged. Save as `dashboard/sales_dashboard.pbix`.

## Expected query results

| Scope | Checks |
| --- | --- |
| All orders | 10,000 orders, 800 customers, 47,050 units, 853 loss orders |
| Financials | Sales 9,998,409.55, cost 7,677,550.59, profit 2,320,858.96, margin 23.21% |
| Statistics | Median 228.76, population SD 2,318.2054, Pearson 0.866353 |
| Monthly | 24 rows, January 2023 growth blank, February 2023 growth -20.61% |
| Technology, South, 2024 | 408 orders, sales 1,055,149.78, profit 240,887.63 |

The query multiplies ratios by 100 for preview only. Monthly growth is blank
when the selection spans several months or the previous month has no sales.
Use Product Profit Rank on rows grouped by product name and Category Sales
Share on rows grouped by category.
