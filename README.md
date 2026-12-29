# FUTURE_DS_01 - Business Sales Performance Analytics

## Objective
Find revenue trends, top-selling products, high-value categories and regional performance.

## Dataset
Sample Superstore: 9,994 rows, 21 columns, US orders, 2014-2017.

## Tools
Python, pandas, matplotlib

## Cleaning
Checked missing values (none) and duplicate rows (none), converted dates, added Year and Month columns.

## Dashboard
![Dashboard](outputs/dashboard.png)

## KPIs
Sales $2,297,201 | Profit $286,397 | Margin 12.5% | Orders 5,009 | Average order value $459

## Insights
1. Sales grew from $484K (2014) to $733K (2017), about 51%. They dipped slightly in 2015.
2. Sales usually peak in September, November and December and are low in January and February.
3. Technology leads in sales ($836K) and profit ($145K).
4. Furniture sells $742K but earns only a 2.5% margin. Tables lose $17.7K.
5. West is the strongest region. Central has the lowest margin (7.9%).
6. Texas, Ohio, Pennsylvania and Illinois are loss-making states.
7. Orders discounted 30% or more lose money at every discount level.
8. The top product by sales is the Canon imageCLASS 2200 Copier ($61.6K).

## Recommendations
1. Cap discounts at 20%, with manager approval above that.
2. Review pricing and discounts for Tables and Bookcases.
3. Promote high-margin lines: Copiers, Accessories and Paper.
4. Audit discounting in Texas, Ohio, Pennsylvania, Illinois and the Central region.
5. Plan stock and marketing ahead of the September to December peak.

## How to run
    pip install -r requirements.txt
    python sales_analysis.py
    python make_report.py
