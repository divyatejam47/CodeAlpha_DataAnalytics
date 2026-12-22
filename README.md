# CodeAlpha_DataAnalytics

Repository containing exploratory data analysis and data visualization tasks completed for the Data Analytics internship.

## Structure

- `Task2_EDA/`
  - `eda.py`: Loads `sales_data.csv`, inspects shape, data types, missing values, and duplicates, imputes missing ratings using the mean, computes `total_amount = price * quantity`, and exports `cleaned_sales_data.csv`.
  - `eda_summary.md`: Notes on data cleaning steps, checks, and script output.
- `Task3_DataVisualization/`
  - `visualize.py`: Generates charts from `cleaned_sales_data.csv`.
  - `visualization_summary.md`: Summary of visual findings.
  - Charts: `chart1_sales_by_category.png`, `chart2_orders_by_payment.png`, and `chart3_sales_by_product.png`.

## Highlights

- Category performance: Electronics leads overall sales, followed by Home and Stationery.
- Payment preference: UPI accounts for the highest number of orders compared to Card and Cash.
- Top products: Wireless Mouse leads in the product breakdown shown in the charts.
