# Sales analytics report plan

The report will help a retail manager compare revenue, profitability and
losses across products, regions and months in the 2023–2024 sample data.

## Report pages

| Page | Business question | Visuals |
| --- | --- | --- |
| Executive overview | How much did we sell and retain as profit? | Sales, profit, margin, order and customer cards with a monthly trend |
| Products and regions | Which products and regions generate profit or losses? | Category and regional bars, product ranking and a detail table |
| Time analysis | When did sales increase or decline? | Monthly sales, previous-month change and a comparison by year |
| Statistical analysis | How typical is the average order? | Mean and median, sales distribution and a sales versus profit scatter plot |

## Implementation order

1. Import `data/processed/sales_orders_cleaned.csv` as `SalesOrders`.
   Use UTF-8, comma delimiters and a decimal point. Check that each row
   represents one order and retain orders with negative profit.
2. Relate a calendar table to `order_date` for monthly comparisons.
   Sort months chronologically across both years.
3. Define DAX measures and record them in `dashboard/dax_measures.txt`.
   Calculate margin as total profit divided by total sales. Use population
   standard deviation to match the Python analysis.
4. Build the four pages in `dashboard/sales_dashboard.pbix`. Add year,
   region, category and segment filters with a reset action.
5. Compare the report with the Python outputs in `results/`. Keep summary
   rows separate from order data. In particular, compare category totals
   and subcategory totals separately to avoid counting sales twice.

## Acceptance checks

- With filters cleared, verify 10,000 orders, 800 customers, 853 loss-making
  orders, sales of 9,998,409.55 and profit of 2,320,858.96.
- Select Technology, South and 2024 together. Verify 408 orders, sales of
  1,055,149.78 and profit of 240,887.63. Reset and check the original totals.
- Verify that January 2023 has no previous-month change and that February
  2023 shows a decline of 20.61%.
- Record expected and observed values, explain discrepancies and save
  screenshots of the pages and model in `dashboard/screenshots/`.
