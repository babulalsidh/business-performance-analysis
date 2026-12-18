"""
Business Performance Analysis & Reporting
Dataset: Sales_Dataset.csv (1,194 sales line items, Mar 2020 - Mar 2025)
Works in Google Colab or locally. Put Sales_Dataset.csv next to this file.
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
OUT = "charts"
import os; os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- 1. LOAD
df = pd.read_csv("Sales_Dataset.csv")
print("Rows, columns:", df.shape)

# ---------------------------------------------------------------- 2. DATA QUALITY CHECKS
print("\nMissing values:\n", df.isnull().sum().sum(), "in total")
print("Fully duplicate rows:", df.duplicated().sum())

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month
df["Year-Month"] = df["Order Date"].dt.to_period("M").astype(str)
df["Margin %"] = df["Profit"] / df["Amount"] * 100

# Order ID is NOT a unique key in this file: the same ID appears with different customers/dates.
g = df.groupby("Order ID").agg(rows=("Order ID", "size"),
                               customers=("CustomerName", "nunique"),
                               dates=("Order Date", "nunique"))
print(f"\nUnique Order IDs: {len(g)} for {len(df)} rows")
print(f"Order IDs linked to >1 customer: {(g.customers > 1).sum()}")
print("=> Each ROW is treated as one sales line item (not one order).")

# Checks that passed
assert (df["Profit"] <= df["Amount"]).all(), "profit above sales?"
assert (df["Amount"] > 0).all() and (df["Quantity"] > 0).all()
print("Profit never exceeds sales; no zero/negative amounts or quantities.")

# Partial years (important for trend analysis)
months_per_year = df.groupby("Year")["Month"].nunique()
print("\nMonths of data per year:\n", months_per_year)

# ---------------------------------------------------------------- 3. KPIs
total_sales = df["Amount"].sum()
total_profit = df["Profit"].sum()
kpis = {
    "Line items": len(df),
    "Total sales": total_sales,
    "Total profit": total_profit,
    "Profit margin %": round(total_profit / total_sales * 100, 2),
    "Units sold": df["Quantity"].sum(),
    "Avg sales per line item": round(df["Amount"].mean(), 0),
    "Unique customers": df["CustomerName"].nunique(),
}
print("\nKPIs"); [print(f"  {k}: {v:,}") for k, v in kpis.items()]

def summary(by):
    s = df.groupby(by).agg(line_items=("Amount", "size"), sales=("Amount", "sum"),
                           profit=("Profit", "sum"), units=("Quantity", "sum"))
    s["margin_%"] = (s["profit"] / s["sales"] * 100).round(1)
    s["sales_share_%"] = (s["sales"] / s["sales"].sum() * 100).round(1)
    return s

by_year = summary("Year")
by_year["months_in_data"] = months_per_year
# Growth is only meaningful between two FULL (12-month) years, so partial years are left blank
full_flag = by_year["months_in_data"] == 12
by_year["sales_growth_%"] = (by_year["sales"].pct_change() * 100).round(1).where(full_flag & full_flag.shift(1, fill_value=False))
by_cat, by_sub = summary("Category"), summary("Sub-Category").sort_values("margin_%")
by_state, by_city = summary("State").sort_values("profit", ascending=False), summary("City").sort_values("margin_%")
by_pay = summary("PaymentMode").sort_values("margin_%")
print("\n", by_year)

# ---------------------------------------------------------------- 4. CHARTS
# (a) yearly sales + margin, partial years marked
fig, ax = plt.subplots(figsize=(8, 4.5))
labels = [f"{y}\n({m} mo)" if m < 12 else str(y) for y, m in zip(by_year.index, by_year["months_in_data"])]
colors = ["#b0b7c3" if m < 12 else "#1f4e79" for m in by_year["months_in_data"]]
ax.bar(labels, by_year["sales"] / 1e6, color=colors)
ax.set_ylabel("Sales (millions)"); ax.set_title("Yearly sales (grey = partial year)")
ax2 = ax.twinx(); ax2.plot(labels, by_year["margin_%"], color="#e07b00", marker="o")
ax2.set_ylabel("Profit margin %"); ax2.set_ylim(15, 35); ax2.grid(False)
plt.tight_layout(); plt.savefig(f"{OUT}/1_yearly_sales_margin.png", dpi=150); plt.close()

# (b) margin by sub-category
fig, ax = plt.subplots(figsize=(8, 5))
sns.barplot(x=by_sub["margin_%"], y=by_sub.index, color="#1f4e79", ax=ax)
ax.axvline(kpis["Profit margin %"], color="#e07b00", ls="--", label=f"Overall {kpis['Profit margin %']}%")
ax.set_xlabel("Profit margin %"); ax.set_title("Profit margin by sub-category"); ax.legend()
plt.tight_layout(); plt.savefig(f"{OUT}/2_margin_by_subcategory.png", dpi=150); plt.close()

# (c) profit by state
fig, ax = plt.subplots(figsize=(8, 4.5))
sns.barplot(x=by_state.index, y=by_state["profit"] / 1e3, color="#1f4e79", ax=ax)
ax.set_ylabel("Profit (thousands)"); ax.set_xlabel(""); ax.set_title("Profit by state")
plt.tight_layout(); plt.savefig(f"{OUT}/3_profit_by_state.png", dpi=150); plt.close()

# (d) payment mode margin
fig, ax = plt.subplots(figsize=(7, 4.5))
sns.barplot(x=by_pay.index, y=by_pay["margin_%"], color="#1f4e79", ax=ax)
ax.set_ylabel("Profit margin %"); ax.set_xlabel(""); ax.set_title("Profit margin by payment mode")
plt.tight_layout(); plt.savefig(f"{OUT}/4_margin_by_payment_mode.png", dpi=150); plt.close()

# (e) monthly seasonality (full years 2021-2024 only)
full = df[df["Year"].between(2021, 2024)]
m = full.groupby("Month")["Amount"].sum(); m = m / m.sum() * 100
fig, ax = plt.subplots(figsize=(8, 4.5))
sns.barplot(x=m.index, y=m.values, color="#1f4e79", ax=ax)
ax.set_xlabel("Month"); ax.set_ylabel("% of annual sales"); ax.set_title("Seasonality, 2021-2024")
plt.tight_layout(); plt.savefig(f"{OUT}/5_monthly_seasonality.png", dpi=150); plt.close()

# ---------------------------------------------------------------- 5. EXPORT
with pd.ExcelWriter("analysis_tables.xlsx") as w:
    by_year.to_excel(w, sheet_name="By Year"); by_cat.to_excel(w, sheet_name="By Category")
    by_sub.to_excel(w, sheet_name="By Sub-Category"); by_state.to_excel(w, sheet_name="By State")
    by_city.to_excel(w, sheet_name="By City"); by_pay.to_excel(w, sheet_name="By Payment Mode")
df.to_csv("sales_cleaned.csv", index=False)
print("\nDone: charts/, analysis_tables.xlsx, sales_cleaned.csv")
