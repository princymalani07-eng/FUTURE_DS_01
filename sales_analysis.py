import os
import pandas as pd
import matplotlib.pyplot as plt
plt.rcParams["text.parse_math"] = False

os.makedirs("outputs", exist_ok=True)

# 1. Load
df = pd.read_csv("data/superstore.csv", encoding="latin1")

# 2. Clean
df = df.drop_duplicates()
df["Order Date"] = pd.to_datetime(df["Order Date"], format="%m/%d/%Y")
df["Ship Date"] = pd.to_datetime(df["Ship Date"], format="%m/%d/%Y")
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.to_period("M").dt.to_timestamp()
df.to_csv("outputs/cleaned_superstore.csv", index=False)

# 3. KPIs
sales, profit = df["Sales"].sum(), df["Profit"].sum()
orders = df["Order ID"].nunique()
print(f"Sales: ${sales:,.0f} | Profit: ${profit:,.0f} | Margin: {profit/sales:.1%}")
print(f"Orders: {orders:,} | Avg order value: ${sales/orders:,.0f}")

# 4. Analysis
def summary(col):
    t = df.groupby(col)[["Sales", "Profit"]].sum()
    t["Margin %"] = t["Profit"] / t["Sales"] * 100
    return t.sort_values("Sales", ascending=False).round(2)

for col in ["Year", "Category", "Sub-Category", "Region", "Segment", "State"]:
    t = summary(col)
    t.to_csv(f"outputs/by_{col.lower().replace('-', '_')}.csv")
    print(f"\n--- {col} ---\n{t.head(17)}")

top = summary("Product Name").head(10)
top.to_csv("outputs/top10_products.csv")
print("\n--- Top 10 products ---\n", top)

d = df.groupby("Discount")[["Sales", "Profit"]].sum()
print("\n--- Discount ---\n", d.round(0))

# 5. Dashboard
fig, ax = plt.subplots(3, 2, figsize=(16, 15))
fig.suptitle(f"Sales Performance Dashboard (2014-2017)\nSales ${sales:,.0f}   |   Profit ${profit:,.0f}   |   "
             f"Margin {profit/sales:.1%}   |   Orders {orders:,}", fontsize=16, fontweight="bold")

m = df.groupby("Month")["Sales"].sum()
ax[0, 0].plot(m.index, m.values, marker="o", ms=3)
ax[0, 0].set_title("Monthly Sales Trend")

c = summary("Category")
c[["Sales", "Profit"]].plot.bar(ax=ax[0, 1], rot=0, title="Sales & Profit by Category")

r = summary("Region")
r[["Sales", "Profit"]].plot.bar(ax=ax[1, 0], rot=0, title="Regional Performance")

s = summary("Sub-Category")["Profit"].sort_values()
s.plot.barh(ax=ax[1, 1], color=["crimson" if v < 0 else "seagreen" for v in s], title="Profit by Sub-Category")

p = top["Sales"].sort_values()
p.index = [n[:32] for n in p.index]
p.plot.barh(ax=ax[2, 0], title="Top 10 Products by Sales")

d["Profit"].plot.bar(ax=ax[2, 1], color=["crimson" if v < 0 else "seagreen" for v in d["Profit"]],
                     title="Profit by Discount Level")

for a in ax.flat:
    a.set_ylabel("")
    a.set_xlabel("")
plt.tight_layout()
plt.savefig("outputs/dashboard.png", dpi=130)
