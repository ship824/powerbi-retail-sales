# Data model

A textbook star schema: one fact table in the middle, four dimensions
around it, every relationship one-to-many and single-direction.

```mermaid
erDiagram
    dim_date ||--o{ fact_sales : "Date -> OrderDate"
    dim_product ||--o{ fact_sales : "ProductKey"
    dim_customer ||--o{ fact_sales : "CustomerKey"
    dim_store ||--o{ fact_sales : "StoreKey"

    dim_date {
        int DateKey PK
        date Date
        int Year
        text Quarter
        int MonthNumber
        text MonthName
        text YearMonth
        text WeekdayName
        text IsWeekend
    }
    dim_product {
        int ProductKey PK
        text ProductCode
        text ProductName
        text Category
        text Subcategory
        text Brand
        money UnitCost
        money UnitPrice
    }
    dim_customer {
        int CustomerKey PK
        text CustomerName
        text Segment
        text City
        text Country
        text Region
        date SignupDate
    }
    dim_store {
        int StoreKey PK
        text StoreName
        text City
        text Country
        text Region
        text StoreType
        date OpenDate
    }
    fact_sales {
        text SalesOrderID
        int DateKey FK
        date OrderDate
        int ProductKey FK
        int CustomerKey FK
        int StoreKey FK
        int Quantity
        money UnitPrice
        pct Discount
        money SalesAmount
        money TotalCost
        money Profit
        text Channel
        text PaymentMethod
        text IsReturned
    }
```

## Relationships

| From | Column | To | Column | Cardinality | Cross-filter |
|---|---|---|---|---|---|
| `fact_sales` | `OrderDate` | `dim_date` | `Date` | Many to one | Single |
| `fact_sales` | `ProductKey` | `dim_product` | `ProductKey` | Many to one | Single |
| `fact_sales` | `CustomerKey` | `dim_customer` | `CustomerKey` | Many to one | Single |
| `fact_sales` | `StoreKey` | `dim_store` | `StoreKey` | Many to one | Single |

`dim_date` joins on the real date rather than `DateKey` so that
time-intelligence functions work without an extra lookup. `DateKey` stays
in the fact table because integer keys are what you would use against a
warehouse, and it is useful for debugging.

## Choices worth explaining in an interview

**One date table, marked as such.** `dim_date` is marked with Table tools >
Mark as date table. Without that, `TOTALYTD` and `SAMEPERIODLASTYEAR`
quietly return the wrong thing when the model has more than one date
column.

**Single-direction filters only.** Bi-directional cross-filtering is
convenient and then it is ambiguous. Nothing in this report needs it.

**Measures in a separate table.** `_Measures` is an empty table that holds
nothing but measures, so the field list reads as *what you can calculate*
followed by *what you can slice by*.

**No calculated columns in the fact table.** `Profit` is materialised
upstream in Power Query, where it compresses, rather than in DAX, where it
would be recomputed and would bloat the model.

**Degenerate dimensions stay put.** `Channel`, `PaymentMethod` and
`IsReturned` describe the transaction, not the product or the customer, so
they live on the fact table instead of in a dimension of their own.

## Sort-by columns

Set these in Column tools > Sort by column, or the report sorts months
alphabetically and the charts look broken:

| Column | Sort by |
|---|---|
| `dim_date[MonthName]` | `MonthNumber` |
| `dim_date[MonthShort]` | `MonthNumber` |
| `dim_date[YearMonth]` | `YearMonthSort` |
| `dim_date[WeekdayName]` | `DayOfWeek` |
