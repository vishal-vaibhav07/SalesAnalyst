# Power BI Dashboard Guide

## Data Import
1. Open Power BI Desktop
2. Get Data → Text/CSV
3. Load `data/cleaned/superstore_cleaned.csv`
4. OR load individual KPI CSVs from `data/cleaned/kpi_exports/`

---

## Data Model (Power Query Transformations)

```
- order_date → Date type
- sales, profit → Decimal Number
- quantity → Whole Number
- discount → Percentage
- order_year, order_month → Whole Number (add if missing)
```

---

## DAX Measures

```dax
-- Core Measures
Total Sales = SUM(superstore_cleaned[sales])

Total Profit = SUM(superstore_cleaned[profit])

Profit Margin % = DIVIDE([Total Profit], [Total Sales]) * 100

Total Orders = DISTINCTCOUNT(superstore_cleaned[order_id])

Avg Order Value = DIVIDE([Total Sales], [Total Orders])

Total Units Sold = SUM(superstore_cleaned[quantity])

-- YoY Growth
Sales YoY % =
VAR CurrentYear = CALCULATE([Total Sales], DATESYTD(superstore_cleaned[order_date]))
VAR PrevYear    = CALCULATE([Total Sales], SAMEPERIODLASTYEAR(DATESYTD(superstore_cleaned[order_date])))
RETURN DIVIDE(CurrentYear - PrevYear, PrevYear) * 100

-- MoM Growth
Sales MoM % =
VAR CurrentMonth = [Total Sales]
VAR PrevMonth    = CALCULATE([Total Sales], DATEADD(superstore_cleaned[order_date], -1, MONTH))
RETURN DIVIDE(CurrentMonth - PrevMonth, PrevMonth) * 100

-- Profit Status
Profit Status =
IF([Total Profit] >= 0, "Profitable", "Loss")
```

---

## Visuals to Build

### Page 1: Executive Summary
| Visual | Type | Fields |
|--------|------|--------|
| Total Sales | Card | [Total Sales] |
| Total Profit | Card | [Total Profit] |
| Profit Margin | Card | [Profit Margin %] |
| Total Orders | Card | [Total Orders] |
| Sales by Region | Map / Bar | Region, [Total Sales] |
| Monthly Trend | Line Chart | order_date (Month), [Total Sales], [Total Profit] |

### Page 2: Product Analysis
| Visual | Type | Fields |
|--------|------|--------|
| Top 10 Products | Bar Chart | product_name, [Total Sales] |
| Category Breakdown | Treemap | category, sub_category, [Total Sales] |
| Category Profit | Clustered Bar | category, [Total Sales], [Total Profit] |
| Loss Products | Table | product_name, [Total Sales], [Total Profit] |

### Page 3: Regional Deep Dive
| Visual | Type | Fields |
|--------|------|--------|
| Region Map | Filled Map | state, [Total Sales] |
| Region vs Profit | Scatter | region, [Total Sales], [Total Profit] |
| State Performance | Table | state, [Total Sales], [Total Profit], [Profit Margin %] |

### Page 4: Trends & Forecasting
| Visual | Type | Fields |
|--------|------|--------|
| Monthly Revenue | Line | Month, [Total Sales] |
| Quarterly Sales | Column | Quarter, [Total Sales] |
| YoY Comparison | Line | Month, [Total Sales] with Year legend |
| Forecast | Analytics pane → Forecast (12 months) |

---

## Filters / Slicers
- Year (2014–2017)
- Region
- Category
- Segment
- Ship Mode

## Theme
Use a clean corporate theme: dark navy header, white cards, blue/orange accent colors.
