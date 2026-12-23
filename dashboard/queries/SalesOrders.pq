// Create a Text parameter named SalesCsvPath with the full path to
// data/processed/sales_orders_cleaned.csv before running this query.
let
    Source = Csv.Document(
        File.Contents(SalesCsvPath),
        [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
    ),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),

    // The source uses decimal points regardless of the Windows locale.
    Orders = Table.TransformColumnTypes(Headers, {
        {"order_id", type text},
        {"order_date", type date},
        {"ship_date", type date},
        {"ship_mode", type text},
        {"customer_id", type text},
        {"customer_name", type text},
        {"segment", type text},
        {"region", type text},
        {"state", type text},
        {"city", type text},
        {"category", type text},
        {"sub_category", type text},
        {"product_name", type text},
        {"quantity", Int64.Type},
        {"unit_price", Currency.Type},
        {"discount", type number},
        {"sales", Currency.Type},
        {"cost", Currency.Type},
        {"profit", Currency.Type}
    }, "en-US")
in
    Orders
