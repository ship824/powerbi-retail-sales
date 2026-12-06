/* =========================================================================
   Retail Sales Analytics — Power Query (M) source
   -------------------------------------------------------------------------
   One block per query. In Power BI Desktop:

     Home > Transform data > New Source > Blank Query
     > Advanced Editor > paste a block > Done
     > rename the query to the name in the header

   Start with the DataFolder parameter: every other query reads from it, so
   the project moves between machines without editing a single step. Set it
   to the `data` folder of your clone, e.g.
     C:\Users\you\repos\powerbi-retail-sales\data
   ========================================================================= */


/* ============================== DataFolder ===============================
   Created through Home > Manage parameters > New parameter
     Name: DataFolder    Type: Text    Required: yes
   The literal below is only the default; change it in the UI, not here. */

"C:\Users\you\repos\powerbi-retail-sales\data"


/* ================================ dim_date ============================== */

let
    Source = Csv.Document(
        File.Contents(DataFolder & "\dim_date.csv"),
        [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
    ),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Typed = Table.TransformColumnTypes(
        Promoted,
        {
            {"DateKey", Int64.Type},
            {"Date", type date},
            {"Year", Int64.Type},
            {"Quarter", type text},
            {"YearQuarter", type text},
            {"MonthNumber", Int64.Type},
            {"MonthName", type text},
            {"MonthShort", type text},
            {"YearMonth", type text},
            {"DayOfMonth", Int64.Type},
            {"DayOfWeek", Int64.Type},
            {"WeekdayName", type text},
            {"IsWeekend", type text}
        }
    ),
    // Sort columns: without these, month names sort alphabetically.
    WithSortKeys = Table.AddColumn(
        Typed,
        "YearMonthSort",
        each [Year] * 100 + [MonthNumber],
        Int64.Type
    )
in
    WithSortKeys


/* ============================== dim_product ============================= */

let
    Source = Csv.Document(
        File.Contents(DataFolder & "\dim_product.csv"),
        [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
    ),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Typed = Table.TransformColumnTypes(
        Promoted,
        {
            {"ProductKey", Int64.Type},
            {"ProductCode", type text},
            {"ProductName", type text},
            {"Category", type text},
            {"Subcategory", type text},
            {"Brand", type text},
            {"UnitCost", Currency.Type},
            {"UnitPrice", Currency.Type}
        }
    ),
    WithMargin = Table.AddColumn(
        Typed,
        "List Margin %",
        each if [UnitPrice] = 0 then null
             else ([UnitPrice] - [UnitCost]) / [UnitPrice],
        Percentage.Type
    ),
    // A banding column gives the report a ready-made grouping to slice by.
    WithPriceBand = Table.AddColumn(
        WithMargin,
        "Price Band",
        each if [UnitPrice] < 100 then "Under 100"
             else if [UnitPrice] < 300 then "100 - 299"
             else if [UnitPrice] < 700 then "300 - 699"
             else "700 and above",
        type text
    )
in
    WithPriceBand


/* ============================= dim_customer ============================= */

let
    Source = Csv.Document(
        File.Contents(DataFolder & "\dim_customer.csv"),
        [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
    ),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Typed = Table.TransformColumnTypes(
        Promoted,
        {
            {"CustomerKey", Int64.Type},
            {"CustomerName", type text},
            {"Segment", type text},
            {"City", type text},
            {"Country", type text},
            {"Region", type text},
            {"SignupDate", type date}
        }
    ),
    Trimmed = Table.TransformColumns(
        Typed,
        {
            {"CustomerName", Text.Trim, type text},
            {"City", Text.Trim, type text}
        }
    )
in
    Trimmed


/* =============================== dim_store ============================== */

let
    Source = Csv.Document(
        File.Contents(DataFolder & "\dim_store.csv"),
        [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
    ),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Typed = Table.TransformColumnTypes(
        Promoted,
        {
            {"StoreKey", Int64.Type},
            {"StoreName", type text},
            {"City", type text},
            {"Country", type text},
            {"Region", type text},
            {"StoreType", type text},
            {"OpenDate", type date}
        }
    )
in
    Typed


/* =============================== fact_sales =============================
   The fact table carries keys and measures only. Descriptive columns stay
   in the dimensions, which keeps the model small and the filters obvious.
   Channel and payment method are the exception: they describe the
   transaction itself, so they belong here as degenerate dimensions. */

let
    Source = Csv.Document(
        File.Contents(DataFolder & "\fact_sales.csv"),
        [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
    ),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Typed = Table.TransformColumnTypes(
        Promoted,
        {
            {"SalesOrderID", type text},
            {"DateKey", Int64.Type},
            {"OrderDate", type date},
            {"ProductKey", Int64.Type},
            {"CustomerKey", Int64.Type},
            {"StoreKey", Int64.Type},
            {"Quantity", Int64.Type},
            {"UnitPrice", Currency.Type},
            {"Discount", Percentage.Type},
            {"SalesAmount", Currency.Type},
            {"TotalCost", Currency.Type},
            {"Profit", Currency.Type},
            {"Channel", type text},
            {"PaymentMethod", type text},
            {"IsReturned", type text}
        }
    ),
    // Drop rows that lost their keys. There are none in the sample data,
    // but a load that silently keeps orphans is a bad habit to learn.
    NoOrphans = Table.SelectRows(
        Typed,
        each [ProductKey] <> null
            and [CustomerKey] <> null
            and [StoreKey] <> null
    ),
    // Profit arrives pre-calculated; recompute it so the column is never
    // out of step with SalesAmount and TotalCost.
    Recalculated = Table.ReplaceValue(
        NoOrphans,
        each [Profit],
        each [SalesAmount] - [TotalCost],
        Replacer.ReplaceValue,
        {"Profit"}
    )
in
    Recalculated
