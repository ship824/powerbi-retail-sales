# Build guide

About 30 minutes end to end, most of it spent placing visuals. You need
Power BI Desktop (free, Windows) — download it from Microsoft Store or
microsoft.com/power-platform/products/power-bi/desktop.

---

## 1. Load the data (5 min)

1. Clone or download this repository.
2. Open Power BI Desktop > **Blank report**.
3. **Home > Manage parameters > New parameter.** Name it `DataFolder`,
   type **Text**, required, and set the current value to the full path of
   this repo's `data` folder — for example
   `C:\Users\you\repos\powerbi-retail-sales\data`.
4. For each of the five tables in `powerquery/queries.m`:
   **Home > Transform data > New Source > Blank Query >
   Advanced Editor**, paste the block, click Done, and rename the query to
   match the header (`dim_date`, `dim_product`, `dim_customer`,
   `dim_store`, `fact_sales`).
5. **Close & Apply.**

> Quicker alternative if you would rather skip the M: **Home > Get data >
> Text/CSV** on each file in `data`, then set the column types by hand.
> You lose the margin, price-band and sort-key columns, and a couple of
> visuals below depend on them.

## 2. Build the model (5 min)

1. **Model view.** Drag `fact_sales[OrderDate]` onto `dim_date[Date]`, and
   each key column onto its dimension. Confirm every relationship is
   many-to-one with single cross-filter direction.
2. Select `dim_date` > **Table tools > Mark as date table** > choose
   `Date`. Don't skip this one.
3. Set the sort-by columns listed in [data-model.md](data-model.md).
4. **Home > Enter data**, name the table `_Measures`, Load. Add the first
   measure to it, then delete the placeholder `Column1`.
5. Paste the measures from `dax/measures.dax` into `_Measures`
   (Home > New measure, one at a time). If you have
   [Tabular Editor](https://tabulareditor.com) installed, paste the whole
   file at once instead.
6. Format as you go: `Total Sales`, `Gross Profit` and `Average Order
   Value` as currency with 0 decimals; every `%` measure as percentage
   with 1 decimal.

## 3. Page 1 — Executive overview (10 min)

A KPI strip across the top, trend on the left, breakdowns on the right.

| Visual | Type | Fields |
|---|---|---|
| Title | Card | `Report Title` |
| KPI 1 | Card | `Total Sales` |
| KPI 2 | Card | `Gross Profit` |
| KPI 3 | Card | `Profit Margin %` |
| KPI 4 | Card | `Total Orders` |
| KPI 5 | Card | `Sales YoY %` |
| Trend | Line chart | Axis `dim_date[YearMonth]`, values `Total Sales` and `Sales LY` |
| Category mix | Stacked bar | Axis `dim_product[Category]`, values `Total Sales` |
| Region mix | Donut | Legend `dim_customer[Region]`, values `Total Sales` |
| Top products | Bar chart | Axis `dim_product[ProductName]`, values `Top 10 Products Sales` |
| Slicers | Dropdown | `dim_date[Year]`, `dim_customer[Region]`, `dim_product[Category]` |
| Footer | Card | `Last Refresh` |

Two touches that make it look deliberate rather than dragged together:

- On the `Sales YoY %` card, **Format > Callout value > fx** > Format style
  **Field value** > `KPI Colour`. The number turns green above 10% growth,
  blue when positive, red when negative.
- On the trend line, set `Sales LY` to a dashed grey line so the current
  year reads first.

## 4. Page 2 — Product and store detail (10 min)

| Visual | Type | Fields |
|---|---|---|
| Matrix | Matrix | Rows `Category` then `Subcategory`, values `Total Sales`, `Gross Profit`, `Profit Margin %`, `Sales % of Total` |
| Store performance | Clustered bar | Axis `dim_store[StoreName]`, values `Total Sales` and `Sales Target` |
| Channel split | Stacked column | Axis `dim_date[Quarter]`, legend `fact_sales[Channel]`, values `Total Sales` |
| Discount vs margin | Scatter | X `Average Discount %`, Y `Profit Margin %`, details `dim_product[ProductName]`, size `Total Sales` |
| Returns | Card + bar | `Return Rate %`; bar by `dim_product[Category]` |
| Price band | Column chart | Axis `dim_product[Price Band]`, values `Total Quantity` |

Add conditional formatting to the matrix: select it, then
**Format > Cell elements > Profit Margin % > Background colour > fx** with
a red-to-green diverging scale. It turns a wall of numbers into something
you can read at a glance.

## 5. Finish (5 min)

- **View > Themes** — pick one and stay with it. Consistency reads as
  competence more than any individual chart does.
- Turn on **Edit interactions** and stop the KPI cards from being filtered
  by the detail visuals if you want them to stay as page-level totals.
- Give every visual a short, specific title. "Sales by category" beats
  "Total Sales by Category" and both beat no title.
- **File > Save as** > save the `.pbix` outside the repo, or keep it out of
  version control via `.gitignore` (already configured). If you have
  Developer mode enabled, **File > Save as > Power BI project (.pbip)**
  commits as readable text instead.
- Screenshot each page into `docs/` and link them from the README. A
  recruiter looks at the picture before they read anything.

---

## Questions the report should answer

If you can point at a visual for each of these, the build is done.

1. Are we growing, and by how much against the same month last year?
2. Which categories carry the margin, and which carry the volume?
3. Which stores are beating a 10%-growth target and which are behind?
4. Does discounting buy enough volume to pay for the margin it costs?
5. Which products get returned more than the 3% baseline?
