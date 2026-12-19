# Business Performance Analysis & Reporting

**Tools:** Python (Pandas, NumPy, Matplotlib, Seaborn), Google Colab, Microsoft Excel
**Data:** `Sales_Dataset.csv` - 1,194 sales line items, Mar 2020 to Mar 2025, 6 US states, 18 cities, 3 categories, 12 sub-categories, 802 customers

## 1. Business problem
Management needs to know: **how is the business performing, where does profit come from, and where is it leaking?**
The raw file is only a list of transactions. It does not answer these questions until it is cleaned, measured with KPIs, and summarized.

## 2. What I did
1. **Checked data quality** (missing values, duplicates, date format, profit vs sales, Year-Month consistency).
2. **Cleaned and prepared** the data (converted Order Date to datetime, rebuilt Year-Month, added Year, Month and Margin %).
3. **Defined KPIs:** total sales, total profit, profit margin %, units sold, average sales per line item, year-on-year growth.
4. **Analyzed performance** by year, category, sub-category, state, city and payment mode, using margin and share of sales, not only counts.
5. **Reported:** 5 charts, an Excel report with live formulas (`Business_Performance_Report.xlsx`), a one-page dashboard, and the recommendations below.

## 3. Data problems found and how they were handled
| Problem | What it means | How it was handled |
|---|---|---|
| `Order ID` is not unique: 547 IDs for 1,194 rows, and 194 IDs are linked to more than one customer and date | You cannot count "orders" with this column | Each row is treated as a **sales line item**. Nothing was dropped, and the report says "line items", not "orders" |
| 2020 has only 10 months (Mar-Dec) and 2025 only 3 months | Comparing these with full years makes growth look wrong (for example, a fake -79% in 2025) | Year-on-year growth is calculated **only between full years** (2022, 2023, 2024) |
| `Amount` has almost no correlation with `Quantity` (0.05) | Unit price cannot be derived, so price or discount analysis is not possible | Analysis uses `Amount` as the line total and does not claim anything about pricing |
| Checks that passed | No missing values, no duplicate rows, profit never above sales, `Year-Month` matched `Order Date` in all rows | No fix needed |

## 4. Key results
- **Total sales 6,182,639; profit 1,610,697; overall margin 26.05%;** 12,745 units; 802 customers (298, i.e. 37%, bought more than once).
- **Sales peaked in 2022 and then fell:** 1.46M (2022) to 1.23M (2023, -15.8%) to 1.20M (2024, -2.2%). Margin stayed steady (25.6%-26.9% from 2022 to 2024) and average line value stayed near 5,000. The drop came from **fewer sales line items (288 in 2022 vs 234 and 240)**, not from lower margins.
- **The three categories are balanced** (about a third of sales each), so growth has to come from volume and mix, not from one category.
- **Weakest sub-categories by margin:** Phones 22.6% and Pens 23.5%. **Strongest:** Bookcases 28.6%, Paper 28.5%, Chairs 28.4%. The gap is about 6 points.
- **Cash on Delivery has the lowest margin: 22.4%** against 26.6%-27.3% for every other payment mode. COD is 18.5% of sales.
- **Ohio and Illinois have the lowest state margins** (24.5% and 24.6%); Florida is highest (28.3%). By city, Columbus and Springfield are lowest (22.8%) and Miami is highest (29.6%).
- **Seasonality (2021-2024):** December (11.2%) and October (10.3%) are the strongest months; January (5.5%) and September (5.9%) are the weakest.
- **No customer dependence:** the top 10 customers are only 4.1% of sales.

## 5. Recommendations
1. **Win back volume.** Margin is stable but line items fell after 2022, so focus on sales volume (campaigns, repeat-customer offers) rather than on cost cutting.
2. **Review COD.** If COD matched the 26.9% margin of other payment modes, profit would be about **51,000 higher** (illustrative, same sales). Check COD returns, handling and fees, or nudge customers to UPI and cards.
3. **Fix or reprice low-margin lines:** Phones and Pens first.
4. **Look into Ohio and Illinois** (Columbus, Springfield and Chicago are all below 23.5%).
5. **Plan around seasonality:** build stock and campaigns before October and December, and run offers in January and September.

## 6. Dashboard
![Business Performance Dashboard](dashboard/business_performance_dashboard.png)

A one-page summary of the analysis, built with Python (Matplotlib) from `sales_cleaned.csv` using [`build_dashboard.py`](build_dashboard.py). It shows the headline KPIs, sales by year (partial years in grey, growth only between full years), profit margin by sub-category and payment mode (red = below the overall margin), profit by state, seasonality, and the key takeaways.

## 7. Limits of this analysis
- No cost, discount, return or unit-price columns, so the reason behind a low margin cannot be proven from this file. The recommendations are things to investigate and test.
- Order-level analysis (basket size, orders per customer) is not possible because Order ID is unreliable.

## 8. Files
| File | Purpose |
|---|---|
| `business_performance_analysis.py` | Full analysis (runs in Colab or locally) |
| `Business_Performance_Report.xlsx` | KPI summary and breakdowns with live formulas, charts, data notes |
| `charts/` | 5 charts |
| `dashboard/business_performance_dashboard.png` | One-page dashboard image |
| `build_dashboard.py` | Script that builds the dashboard image |
| `Sales_Dataset.csv` | Original dataset |
| `sales_cleaned.csv` | Cleaned dataset |

**How to run:**
1. Install the libraries: `pip install pandas numpy matplotlib seaborn openpyxl`
2. Put `Sales_Dataset.csv` next to the scripts.
3. Run `python business_performance_analysis.py` (creates the charts, tables and `sales_cleaned.csv`).
4. Run `python build_dashboard.py` (creates the dashboard image).
