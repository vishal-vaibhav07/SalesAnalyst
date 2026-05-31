# Excel Dashboard Setup Guide

## Sheets to Create

### Sheet 1: Raw Data
- Import `data/cleaned/superstore_cleaned.csv`
- Format as Excel Table (Ctrl+T) → name it `SalesData`

### Sheet 2: KPI Summary (Cards)
| KPI | Formula |
|-----|---------|
| Total Sales | `=SUMIF(SalesData[sales],">0")` |
| Total Profit | `=SUM(SalesData[profit])` |
| Profit Margin % | `=SUM(SalesData[profit])/SUM(SalesData[sales])*100` |
| Total Orders | `=COUNTA(UNIQUE(SalesData[order_id]))` |
| Avg Order Value | `=AVERAGEIF(...)` |

### Sheet 3: Pivot Tables

#### Pivot 1 — Sales by Region
- Rows: Region
- Values: Sum of Sales, Sum of Profit
- Chart: Clustered Bar Chart

#### Pivot 2 — Monthly Trend
- Rows: order_year, order_month
- Values: Sum of Sales
- Chart: Line Chart with markers

#### Pivot 3 — Category Performance
- Rows: Category → Sub-Category
- Values: Sum of Sales, Sum of Profit, Avg of discount
- Chart: Treemap or Stacked Bar

#### Pivot 4 — Top Products
- Rows: product_name
- Values: Sum of Sales
- Filter: Top 10 by Sales
- Chart: Horizontal Bar Chart

### Sheet 4: Dashboard
- Link KPI cards from Sheet 2
- Embed charts from Sheet 3
- Add slicers for: Region, Category, Year, Segment

## Slicers to Add
1. Region (East / West / Central / South)
2. Category (Furniture / Office Supplies / Technology)
3. Year (2014 / 2015 / 2016 / 2017)
4. Segment (Consumer / Corporate / Home Office)

## Conditional Formatting
- Profit column: Red for negative, Green for positive
- Profit Margin: Color scale (Red → Yellow → Green)
