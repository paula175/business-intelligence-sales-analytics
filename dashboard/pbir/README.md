# Sales Analytics report pages

These PBIR pages use the Calendar and SalesOrders model in sales_dashboard.pbix.
They contain the layout and field bindings only. The theme is in ../theme.json.

## Preview in Power BI Desktop

1. Open the saved PBIX, import the theme from the Themes menu and save a
   Power BI Project copy as SalesPreview.pbip in a new local folder outside Git.
2. Close Desktop. In SalesPreview.Report/definition, move the original pages
   folder outside the report as a backup. Copy this entire pages folder there.
   If definition is missing, enable the enhanced PBIR format and save again.
3. Reopen SalesPreview.pbip. Use the bottom tabs to switch pages. Year,
   region and category slicers share selections across pages. Use the Filters
   pane for additional fields such as segment.
4. Verify 10,000 orders with filters cleared. Select 2024, South and Technology.
   Check 408 orders, 317 customers and a 22.83% margin across the first two
   tabs. Check January 2023 growth is blank with filters cleared and February
   is about -20.61%. Check the overall Pearson coefficient is about 0.8664.
5. Check the scatter plot and table field bindings. Power BI can sample
   scatter points. Clear all filters and return to Overview before saving.
6. Save the verified result as a PBIX. If adjusting visuals in Desktop, save
   the project too and bring the edited page definitions back into this folder
   before committing. Keep project caches and local settings out of Git.
