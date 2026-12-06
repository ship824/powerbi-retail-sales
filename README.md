# Retail Sales Analytics — Power BI

A small, complete Power BI project: a star-schema sales model built on
generated retail data, a library of DAX measures, and a two-page report
covering growth, margin, store performance and returns.

Everything here is text, so the whole thing diffs and reviews properly in
git. The `.pbix` is deliberately not committed — see
[Why no .pbix](#why-no-pbix).

```
powerbi-retail-sales/
├── data/                   5 CSV files — 1 fact table, 4 dimensions
├── powerquery/queries.m    Power Query (M) for every table
├── dax/measures.dax        40+ measures, grouped and commented
├── docs/
│   ├── data-model.md       Schema, relationships, design decisions
│   └── build-guide.md      Step-by-step report build (~30 min)
└── scripts/
    └── generate_data.py    Regenerates the dataset, seeded
```

## The dataset

Fictional electronics and home-office retailer, 12 stores across three
regions plus an online channel.

| | |
|---|---|
| Orders | 24,000 |
| Period | Jan 2024 – Nov 2026 |
| Revenue | 23.7M |
| Gross margin | 44.8% |
| Products | 30 across 5 categories |
| Customers | 600 across 16 cities |

The numbers are shaped rather than uniformly random, so the report has
something to actually show: a Q4 peak and a February trough, 17% revenue
growth in 2025, weekends busier than weekdays, enterprise customers buying
in bulk at deeper discounts, and the online store taking share from
physical stores over the three years. Returns sit at a 3% baseline.

Note that 2026 stops at 30 November, so any straight year-over-year
comparison against 2026 is comparing eleven months with twelve. The
`Sales YTD` and `Sales Rolling 12M` measures exist partly to handle that
honestly.

## The model

Star schema, four single-direction one-to-many relationships, one date
table marked as such.

```
                 dim_date
                     │
   dim_product ── fact_sales ── dim_customer
                     │
                 dim_store
```

Full schema, relationship table and the reasoning behind each choice are
in [docs/data-model.md](docs/data-model.md).

## The measures

`dax/measures.dax` is organised in eight groups:

| Group | Examples |
|---|---|
| Core | `Total Sales`, `Gross Profit`, `Profit Margin %`, `Average Order Value` |
| Discount effect | `Gross Sales`, `Total Discount`, `Average Discount %` |
| Returns | `Return Rate %`, `Net Sales`, `Returned Sales` |
| Customers | `Active Customers`, `New Customers`, `Sales per Customer` |
| Time intelligence | `Sales LY`, `Sales YoY %`, `Sales YTD`, `Sales Rolling 3M`, `Sales MoM %` |
| Target vs actual | `Sales Target`, `Sales vs Target %` |
| Ranking and share | `Category Rank`, `Sales % of Total`, `Top 10 Products Sales` |
| Report furniture | `Report Title`, `KPI Colour`, `Last Refresh`, `No Data Message` |

`New Customers` is the one worth reading closely — it finds each
customer's first ever order date across the whole fact table, then counts
the ones that land inside the current filter context, so it stays correct
at any grain from day to year.

## Getting started

1. Clone the repo.
2. Open Power BI Desktop, create a `DataFolder` text parameter pointing at
   this repo's `data` folder.
3. Follow [docs/build-guide.md](docs/build-guide.md).

To regenerate the data with different volumes or date ranges, edit the
constants at the top of `scripts/generate_data.py` and run it. Standard
library only, no dependencies:

```bash
python scripts/generate_data.py
```

The seed is fixed, so the same settings always produce the same numbers
and any figures quoted in documentation or screenshots stay true.

## Why no .pbix

A `.pbix` is a binary archive. Commit one and every change is an opaque
2 MB blob — no diffs, no code review, and merge conflicts that can only be
resolved by picking one file and discarding the other. So the repository
holds the parts that are readable and reviewable (M, DAX, schema docs,
source data) and `.gitignore` keeps the binary out.

Two ways to version the report itself if you want it tracked:

- **Power BI project format (`.pbip`)** — enable it under File > Options >
  Preview features > Power BI Project (.pbip) save option, then
  File > Save as > Power BI project. The model is written as TMDL and the
  report as JSON, both of which diff cleanly.
- **Power BI service with Git integration** — connect a Fabric workspace
  to a repository branch and sync from there.

## Possible extensions

- A `fact_target` table so `Sales Target` reads real budget figures rather
  than last year plus 10%
- Row-level security by `dim_store[Region]`, with a role per regional
  manager
- A customer cohort / retention page using `SignupDate`
- Incremental refresh, which needs the CSVs replaced by a real source
- Field parameters so one chart can switch between sales, profit and units

## Licence

MIT — see [LICENSE](LICENSE). The data is entirely generated; the
companies, products, stores and people in it do not exist.
