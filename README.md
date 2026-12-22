# D2C Sales & Customer Analytics

Analysis of the public Olist Brazilian e-commerce dataset (a marketplace, used here to practise D2C-style analysis).

## Questions
1. How do revenue, orders and average order value change by month?
2. Which categories and states sell the most?
3. How many customers buy again?
4. Do late deliveries get worse reviews?

## Run it
1. Download "Brazilian E-Commerce Public Dataset by Olist" from Kaggle and unzip the CSVs into `data/`.
2. `pip install pandas`
3. From this folder: `python analysis.py`
4. Results appear in `output/`.

## Dashboard (Power BI Desktop)
First run `analysis.py`. Then in Power BI: **Home > Get data > Text/CSV**, and load each file from `output/`.

### Page 1 (do this first)
1. **Card:** `revenue` from `monthly_sales` (Sum). Rename it "Total revenue (R$)".
2. **Card:** `orders` from `monthly_sales` (Sum). Rename it "Total orders".
3. **Line chart:** X-axis `month`, Y-axis `revenue`. If Power BI turns `month` into a date hierarchy, pick `month` instead of "Date Hierarchy" in the X-axis dropdown.
4. **Bar chart:** `category` and `revenue` from `category_sales`. In Filters, choose Top N = 10 by revenue.

### Page 2 (later)
- Bar chart of the top states from `state_sales`.
- Donut chart from `repeat_customers` (`customer_type`, `customers`).
- Column chart from `delivery_vs_reviews` (`delivery`, `avg_review`).

Save as `dashboard.pbix` and add a screenshot to GitHub.

## Notes
- Only delivered orders are counted. Revenue is item price, without freight, in Brazilian reais (R$).
- The first and last months may be incomplete, so don't read them as trends.

## Findings (delivered orders)
- Item revenue was R$13.22 million from 96,478 orders, about R$137 per order.
- November 2017 was the highest month (R$987,765, 7,289 orders).
- Health & beauty was the top category by revenue (R$1.23 million, about 9%).
- SP, RJ and MG brought in about 63% of revenue.
- Only 2,801 of 93,358 customers (3%) ordered more than once.
- Late orders (about 6.7% of reviewed orders) averaged a 2.27 review score, against 4.29 for on-time orders.

## Recommendations
- Test follow-up offers to bring first-time buyers back.
- Track late deliveries and warn customers early when a delay is likely.
- Plan stock and delivery capacity ahead of the November peak.

Data: Olist, from https://github.com/olist/work-at-olist-data
