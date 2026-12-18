# Business Performance Analysis & Reporting

Tools: Python (Pandas, NumPy, Matplotlib, Seaborn), Google Colab, Microsoft Excel
Data: Sales_Dataset.csv - 1,194 sales line items, Mar 2020 to Mar 2025, 6 US states, 18 cities, 3 categories, 12 sub-categories, 802 customers

##1. Business problem

Management needs to know: how is the business performing, where does profit come from, and where is it leaking? The raw file is only a list of transactions. It does not answer these questions until it is cleaned, measured with KPIs, and summarised.

## 2. What I did

Checked data quality (missing values, duplicates, date format, profit vs sales, Year-Month consistency).
Cleaned and prepared the data (converted Order Date to datetime, rebuilt Year-Month, added Year, Month and Margin %).
Defined KPIs: total sales, total profit, profit margin %, units sold, average sales per line item, year-on-year growth.
Analysed performance by year, category, sub-category, state, city and payment mode, using margin and share of sales, not only counts.
Reported: 5 charts, an Excel report with live formulas (Business_Performance_Report.xlsx), and the recommendations below.

## 3. Data problems found and how they were handled

Problem	What it means	How it was handled
Order ID is not unique: 547 IDs for 1,194 rows, and 194 IDs are linked to more than one customer and date	You cannot count "orders" with this column	Each row is treated as a sales line item. Nothing was dropped, and the report says "line items", not "orders"
2020 has only 10 months (Mar-Dec) and 2025 only 3 months	Comparing these with full years makes growth look wrong (for example, a fake -79% in 2025)	Year-on-year growth is calculated only between full years (2022, 2023, 2024)
Amount has almost no correlation with Quantity (0.05)	Unit price cannot be derived, so price or discount analysis is not possible	Analysis uses Amount as the line total and does not claim anything about pricing
Checks that passed	No missing values, no duplicate rows, profit never above sales, Year-Month matched Order Date in all rows	No fix needed

## 4. Key results

Total sales 6,182,639; profit 1,610,697; overall margin 26.05%; 12,745 units; 802 customers (298, i.e. 37%, bought more than once).
Sales peaked in 2022 and then fell: 1.46M (2022) to 1.23M (2023, -15.8%) to 1.20M (2024, -2.2%). Margin stayed steady (25.6%-26.9%) and average line value stayed near 5,000. The drop came from fewer sales line items (288 in 2022 vs 234 and 240), not from lower margins.
The three categories are balanced (about a third of sales each), so growth has to come from volume and mix, not from one category.
Weakest sub-categories by margin: Phones 22.6% and Pens 23.5%. Strongest: Bookcases 28.6%, Paper 28.5%, Chairs 28.4%. The gap is about 6 points.
Cash on Delivery has the lowest margin: 22.4% against 26.6%-27.3% for every other payment mode. COD is 18.5% of sales.
Ohio and Illinois have the lowest state margins (24.5% and 24.6%); Florida is highest (28.3%). By city, Columbus and Springfield are lowest (22.8%) and Miami is highest (29.6%).
Seasonality (2021-2024): December (11.2%) and October (10.3%) are the strongest months; January (5.5%) and September (5.9%) are the weakest.
No customer dependence: the top 10 customers are only 4.1% of sales.

##5. Recommendations
Win back volume. Margin is stable but line items fell after 2022, so focus on sales volume (campaigns, repeat-customer offers) rather than on cost cutting.
Review COD. If COD matched the 26.9% margin of other payment modes, profit would be about 51,000 higher (illustrative, same sales). Check COD returns, handling and fees, or nudge customers to UPI and cards.
Fix or reprice low-margin lines: Phones and Pens first.
Look into Ohio and Illinois (Columbus, Springfield, Chicago are all below 23.5%).
Plan around seasonality: build stock and campaigns before October and December, and run offers in January and September.

## 6. Power BI dashboard

Power BI dashboard

The dashboard has two pages and is built on sales_cleaned.csv with the DAX measures in powerbi/measures.dax.

Page	What it answers	Visuals
1. Executive Overview	How big is the business and is it growing?	KPI cards (sales, profit, margin %, units, line items), sales by year with growth % (full years only), sales and profit by category, slicers for year, category and state
2. Where Profit Leaks	Which products, places and payment modes earn below average?	Margin % by sub-category and by payment mode (bars below the overall margin are red), city margin table, monthly seasonality

##7. Limits of this analysis
No cost, discount, return or unit-price columns, so the reason behind a low margin cannot be proven from this file. The recommendations are things to investigate and test.
Order-level analysis (basket size, orders per customer) is not possible because Order ID is unreliable.

## 8. Files
File	Purpose
business_performance_analysis.py	Full analysis (runs in Colab or locally)
Business_Performance_Report.xlsx	KPI summary and breakdowns with live formulas, charts, data notes
charts/	5 charts
powerbi/	Power BI dashboard (.pbix), DAX measures, screenshot
Sales_Dataset.csv	Original dataset (add the source link here if it came from a public site)
sales_cleaned.csv	Cleaned dataset
