
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]

DEFAULT_DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "sales_orders_cleaned.csv"
)


# Expected dataset structure
EXPECTED_COLUMNS = [
    "order_id",
    "order_date",
    "ship_date",
    "ship_mode",
    "customer_id",
    "customer_name",
    "segment",
    "region",
    "state",
    "city",
    "category",
    "sub_category",
    "product_name",
    "quantity",
    "unit_price",
    "discount",
    "sales",
    "cost",
    "profit",
]


DATE_COLUMNS = [
    "order_date",
    "ship_date",
]


TEXT_COLUMNS = [
    "order_id",
    "ship_mode",
    "customer_id",
    "customer_name",
    "segment",
    "region",
    "state",
    "city",
    "category",
    "sub_category",
    "product_name",
]


NUMERIC_COLUMNS = [
    "quantity",
    "unit_price",
    "discount",
    "sales",
    "cost",
    "profit",
]

DESCRIPTIVE_COLUMNS = [
    "quantity",
    "unit_price",
    "discount",
    "sales",
    "cost",
    "profit",
]

CORRELATION_COLUMNS = [
    "sales",
    "cost",
    "profit",
]

CORRELATION_PAIRS = [
    ("sales", "profit"),
    ("sales", "cost"),
    ("cost", "profit"),
]

GROUPING_NUMERIC_COLUMNS = [
    "quantity",
    "discount",
    "sales",
    "cost",
    "profit",
]

GROUPING_IDENTIFIER_COLUMNS = [
    "order_id",
    "customer_id",
]

TEMPORAL_REQUIRED_COLUMNS = [
    "order_date",
    "order_id",
    "quantity",
    "sales",
    "cost",
    "profit",
]

TEMPORAL_NUMERIC_COLUMNS = [
    "quantity",
    "sales",
    "cost",
    "profit",
]


def load_data(
    file_path: str | Path = DEFAULT_DATA_PATH,
) -> pd.DataFrame:
    """
    Load and validate the processed sales dataset.

    Parameters:
        file_path: Path to the processed CSV file.

    Returns:
        A validated pandas DataFrame.

    Raises:
        FileNotFoundError: If the dataset does not exist.
        ValueError: If the dataset is empty or violates
                    the shared data contract.
    """

    path = Path(file_path)

    # Check whether the file exists.
    if not path.is_file():
        raise FileNotFoundError(
            f"Processed dataset not found: {path}"
        )

    # Load the CSV file.
    try:
        df = pd.read_csv(
            path,
            encoding="utf-8",
        )
    except pd.errors.EmptyDataError as exc:
        raise ValueError(
            "The processed dataset is empty."
        ) from exc
    except (pd.errors.ParserError, UnicodeDecodeError) as exc:
        raise ValueError(
            "The dataset could not be read as a valid UTF-8 CSV file."
        ) from exc

    # Check whether the dataset contains records.
    if df.empty:
        raise ValueError(
            "The processed dataset contains no records."
        )

    # Validate the expected columns and their order.
    actual_columns = list(df.columns)

    if actual_columns != EXPECTED_COLUMNS:
        missing = [
            column
            for column in EXPECTED_COLUMNS
            if column not in actual_columns
        ]

        unexpected = [
            column
            for column in actual_columns
            if column not in EXPECTED_COLUMNS
        ]

        if missing or unexpected:
            raise ValueError(
                f"Invalid dataset columns. "
                f"Missing: {missing}. "
                f"Unexpected: {unexpected}."
            )

        raise ValueError(
            "Dataset columns are not in the expected order."
        )

    # Check for missing values.
    if df.isna().any().any():
        raise ValueError(
            "The dataset contains missing values."
        )

    # Validate text columns.
    for column in TEXT_COLUMNS:
        df[column] = df[column].astype("str")

        if df[column].str.strip().eq("").any():
            raise ValueError(
                f"Column '{column}' contains blank values."
            )

    # Convert date columns to datetime.
    for column in DATE_COLUMNS:
        try:
            df[column] = pd.to_datetime(
                df[column],
                format="%Y-%m-%d",
                errors="raise",
            )
        except (ValueError, TypeError) as exc:
            raise ValueError(
                f"Column '{column}' contains invalid dates."
            ) from exc

    # Convert numeric columns and check finite values.
    for column in NUMERIC_COLUMNS:
        try:
            df[column] = pd.to_numeric(
                df[column],
                errors="raise",
            )
        except (ValueError, TypeError) as exc:
            raise ValueError(
                f"Column '{column}' contains invalid numeric values."
            ) from exc

        values = df[column].to_numpy(dtype=np.float64)

        if not np.isfinite(values).all():
            raise ValueError(
                f"Column '{column}' contains non-finite values."
            )

    # Validate quantity.
    if (df["quantity"] <= 0).any():
        raise ValueError(
            "Quantity must contain positive integers."
        )

    if not np.equal(
        df["quantity"] % 1,
        0,
    ).all():
        raise ValueError(
            "Quantity must contain integer values."
        )

    df["quantity"] = df["quantity"].astype("int64")

    # Validate unit prices.
    if (df["unit_price"] <= 0).any():
        raise ValueError(
            "Unit prices must be positive."
        )

    # Validate discounts.
    if not df["discount"].between(0, 1).all():
        raise ValueError(
            "Discount values must be between 0 and 1."
        )

    # Sales and costs cannot be negative.
    if (df["sales"] < 0).any():
        raise ValueError(
            "Sales values cannot be negative."
        )

    if (df["cost"] < 0).any():
        raise ValueError(
            "Cost values cannot be negative."
        )

    # Negative profit is valid and must be preserved.

    return df

def calculate_descriptive_statistics(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Calculate descriptive statistics for numerical columns.

    Population variance and population standard deviation
    are used because the analysis describes all records
    in the available dataset.

    If a column has no repeated values, its mode is undefined.
    If multiple values share the highest frequency,
    all modes are preserved.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if df.empty:
        raise ValueError("Cannot analyze an empty dataset.")

    missing_columns = [
        column
        for column in DESCRIPTIVE_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing numerical columns: {missing_columns}"
        )

    try:
        numeric_data = df[DESCRIPTIVE_COLUMNS].apply(
            pd.to_numeric,
            errors="raise",
        )
    except (ValueError, TypeError) as exc:
        raise ValueError(
            "Descriptive statistics require numerical data."
        ) from exc

    values_matrix = numeric_data.to_numpy(
        dtype=np.float64
    )

    if not np.isfinite(values_matrix).all():
        raise ValueError(
            "Numerical columns contain non-finite values."
        )

    results = []

    for column in DESCRIPTIVE_COLUMNS:
        values = numeric_data[column].to_numpy(
            dtype=np.float64
        )

        frequencies = numeric_data[column].value_counts()

        maximum_frequency = int(frequencies.max())

        if maximum_frequency > 1:
            modes = sorted(
                frequencies[
                    frequencies == maximum_frequency
                ].index.tolist()
            )

            mode_value = "; ".join(
                format(float(value), ".15g")
                for value in modes
            )

            number_of_modes = len(modes)
            mode_frequency = maximum_frequency

        else:
            mode_value = pd.NA
            number_of_modes = 0
            mode_frequency = 0

        mean_value = float(np.mean(values))

        variance = float(
            np.var(values, ddof=0)
        )

        standard_deviation = float(
            np.std(values, ddof=0)
        )

        results.append({
            "variable": column,
            "count": len(values),
            "mean": mean_value,
            "median": float(np.median(values)),
            "mode": mode_value,
            "number_of_modes": number_of_modes,
            "mode_frequency": mode_frequency,
            "minimum": float(np.min(values)),
            "maximum": float(np.max(values)),
            "variance_population": variance,
            "standard_deviation_population": (
                standard_deviation
            ),
        })

    return pd.DataFrame(results)

def export_results(
    results: pd.DataFrame,
    filename: str,
    output_dir: str | Path = PROJECT_ROOT / "results",
) -> Path:
    """
    Export analytical results to a UTF-8 CSV file.

    Parameters:
        results: DataFrame containing analytical results.
        filename: Name of the output CSV file.
        output_dir: Destination directory.

    Returns:
        Path to the generated CSV file.
    """

    if not isinstance(results, pd.DataFrame):
        raise TypeError(
            "Results must be a pandas DataFrame."
        )

    if not isinstance(filename, str):
        raise TypeError(
            "Filename must be a string."
        )

    filename_path = Path(filename)

    if (
        not filename
        or filename_path.name != filename
        or filename_path.suffix.lower() != ".csv"
    ):
        raise ValueError(
            "A valid CSV filename without directory paths is required."
        )

    output_path = Path(output_dir) / filename

    # Create the output directory if it does not exist.
    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    # Export without the DataFrame index.
    results.to_csv(
        output_path,
        index=False,
        encoding="utf-8",
        lineterminator="\n",
    )

    return output_path

def calculate_correlation(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Calculate Pearson and Spearman correlations
    for the selected financial indicators.

    Two-sided p-values are calculated for both methods.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError(
            "Input must be a pandas DataFrame."
        )

    if df.empty:
        raise ValueError(
            "Cannot calculate correlations on an empty dataset."
        )

    missing_columns = [
        column
        for column in CORRELATION_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing correlation columns: {missing_columns}"
        )

    if len(df) < 2:
        raise ValueError(
            "At least two observations are required."
        )

    try:
        numeric_data = df[CORRELATION_COLUMNS].apply(
            pd.to_numeric,
            errors="raise",
        )
    except (ValueError, TypeError) as exc:
        raise ValueError(
            "Correlation analysis requires numerical data."
        ) from exc

    values_matrix = numeric_data.to_numpy(
        dtype=np.float64
    )

    if not np.isfinite(values_matrix).all():
        raise ValueError(
            "Correlation data contains non-finite values."
        )

    results = []

    for variable_x, variable_y in CORRELATION_PAIRS:
        x = numeric_data[variable_x]
        y = numeric_data[variable_y]

        if x.nunique() < 2 or y.nunique() < 2:
            raise ValueError(
                f"Correlation cannot be calculated for "
                f"constant variables: {variable_x}, {variable_y}."
            )

        pearson_result = stats.pearsonr(x, y)

        spearman_result = stats.spearmanr(x, y)

        results.append({
            "variable_x": variable_x,
            "variable_y": variable_y,
            "observations": len(df),
            "pearson_correlation": float(
                pearson_result.statistic
            ),
            "pearson_p_value": float(
                pearson_result.pvalue
            ),
            "spearman_correlation": float(
                spearman_result.statistic
            ),
            "spearman_p_value": float(
                spearman_result.pvalue
            ),
        })

    return pd.DataFrame(results)

def _aggregate_by_group(
    df: pd.DataFrame,
    group_columns: list[str],
) -> pd.DataFrame:
    """
    Aggregate sales indicators by one or more dimensions.

    The function calculates sales, costs, profit,
    quantities, customer counts and profitability.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError(
            "Input must be a pandas DataFrame."
        )

    if df.empty:
        raise ValueError(
            "Cannot analyze an empty dataset."
        )

    required_columns = (
        group_columns
        + GROUPING_IDENTIFIER_COLUMNS
        + GROUPING_NUMERIC_COLUMNS
    )

    missing_columns = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing grouping columns: {missing_columns}"
        )

    data = df[required_columns].copy()

    if data.isna().any().any():
        raise ValueError(
            "Grouping data contains missing values."
        )

    for column in group_columns:
        blank_values = (
            data[column]
            .astype("string")
            .str.strip()
            .eq("")
        )

        if blank_values.any():
            raise ValueError(
                f"Grouping column '{column}' contains blank values."
            )

    for column in GROUPING_NUMERIC_COLUMNS:
        try:
            data[column] = pd.to_numeric(
                data[column],
                errors="raise",
            )
        except (ValueError, TypeError) as exc:
            raise ValueError(
                f"Column '{column}' must contain numeric values."
            ) from exc

    numeric_values = data[
        GROUPING_NUMERIC_COLUMNS
    ].to_numpy(dtype=np.float64)

    if not np.isfinite(numeric_values).all():
        raise ValueError(
            "Grouping data contains non-finite values."
        )

    grouped = data.groupby(
        group_columns,
        sort=True,
        observed=True,
    )

    results = grouped.agg(
        order_count=("order_id", "nunique"),
        unique_customers=("customer_id", "nunique"),
        total_quantity=("quantity", "sum"),
        total_sales=("sales", "sum"),
        total_cost=("cost", "sum"),
        total_profit=("profit", "sum"),
        average_sales_per_order=("sales", "mean"),
        average_profit_per_order=("profit", "mean"),
        average_discount=("discount", "mean"),
        loss_order_count=(
            "profit",
            lambda values: int((values < 0).sum()),
        ),
    ).reset_index()

    results["profit_margin_pct"] = np.where(
        results["total_sales"] != 0,
        (
            results["total_profit"]
            / results["total_sales"]
        ) * 100,
        np.nan,
    )

    return results.sort_values(
        "total_sales",
        ascending=False,
    ).reset_index(drop=True)

def analyze_categories(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Analyze sales by product categories and subcategories.

    The output contains both category-level
    and subcategory-level results.
    """

    category_results = _aggregate_by_group(
        df,
        ["category"],
    )

    category_results.insert(
        0,
        "analysis_level",
        "category",
    )

    category_results["sub_category"] = pd.NA

    subcategory_results = _aggregate_by_group(
        df,
        ["category", "sub_category"],
    )

    subcategory_results.insert(
        0,
        "analysis_level",
        "sub_category",
    )

    results = pd.concat(
        [
            category_results,
            subcategory_results,
        ],
        ignore_index=True,
    )

    return results[
        [
            "analysis_level",
            "category",
            "sub_category",
            "order_count",
            "unique_customers",
            "total_quantity",
            "total_sales",
            "total_cost",
            "total_profit",
            "average_sales_per_order",
            "average_profit_per_order",
            "average_discount",
            "profit_margin_pct",
            "loss_order_count",
        ]
    ]

def analyze_regions(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Analyze sales performance by geographical region.
    """

    return _aggregate_by_group(
        df,
        ["region"],
    )

def analyze_monthly_sales(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Analyze monthly sales, costs, profits and quantities.

    The function generates a continuous monthly time series
    and calculates percentage changes in sales compared
    with the previous month.

    Months without orders are represented with zero values.
    Percentage change is undefined when the previous month
    has zero sales or when no previous month exists.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError(
            "Input must be a pandas DataFrame."
        )

    if df.empty:
        raise ValueError(
            "Cannot analyze an empty dataset."
        )

    missing_columns = [
        column
        for column in TEMPORAL_REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing temporal analysis columns: {missing_columns}"
        )

    data = df[TEMPORAL_REQUIRED_COLUMNS].copy()

    if data.isna().any().any():
        raise ValueError(
            "Temporal analysis data contains missing values."
        )

    # Convert order dates to datetime.
    try:
        data["order_date"] = pd.to_datetime(
    data["order_date"],
    format="%Y-%m-%d",
    errors="raise",
        )
    except (ValueError, TypeError) as exc:
        raise ValueError(
            "Invalid order dates in temporal analysis."
        ) from exc

    if data["order_date"].isna().any():
        raise ValueError(
            "Order dates cannot contain missing values."
        )

    # Convert numerical columns.
    for column in TEMPORAL_NUMERIC_COLUMNS:
        try:
            data[column] = pd.to_numeric(
                data[column],
                errors="raise",
            )
        except (ValueError, TypeError) as exc:
            raise ValueError(
                f"Column '{column}' must contain numeric values."
            ) from exc

    numeric_values = data[
        TEMPORAL_NUMERIC_COLUMNS
    ].to_numpy(dtype=np.float64)

    if not np.isfinite(numeric_values).all():
        raise ValueError(
            "Temporal analysis contains non-finite values."
        )

    # Extract the year and month from the order date.
    data["year_month"] = data["order_date"].dt.to_period("M")

    # Aggregate observations by month.
    monthly = data.groupby(
        "year_month",
        sort=True,
        observed=True,
    ).agg(
        order_count=("order_id", "nunique"),
        total_quantity=("quantity", "sum"),
        total_sales=("sales", "sum"),
        total_cost=("cost", "sum"),
        total_profit=("profit", "sum"),
    )

    # Generate a continuous monthly index.
    complete_month_range = pd.period_range(
        start=monthly.index.min(),
        end=monthly.index.max(),
        freq="M",
    )

    monthly = monthly.reindex(
        complete_month_range
    )

    # Fill months without orders with zero values.
    monthly = monthly.fillna(0)

    monthly["order_count"] = monthly[
        "order_count"
    ].astype("int64")

    monthly["total_quantity"] = monthly[
        "total_quantity"
    ].astype("int64")

    # Calculate percentage change in sales.
    previous_month_sales = monthly[
        "total_sales"
    ].shift(1)

    monthly["sales_change_pct"] = (
        monthly["total_sales"]
        .div(previous_month_sales)
        .sub(1)
        .mul(100)
    ).where(previous_month_sales > 0)

    # Construct the final results table.
    results = pd.DataFrame({
        "year_month": monthly.index.astype(str),
        "year": monthly.index.year,
        "month": monthly.index.month,
        "order_count": monthly["order_count"].values,
        "total_quantity": monthly["total_quantity"].values,
        "total_sales": monthly["total_sales"].values,
        "total_cost": monthly["total_cost"].values,
        "total_profit": monthly["total_profit"].values,
        "sales_change_pct": monthly["sales_change_pct"].values,
    })

    return results
