import numpy as np
import pandas as pd
import pytest

from src.statistical_analysis import (
    load_data,
    calculate_descriptive_statistics,
    export_results,
    calculate_correlation,
    analyze_categories,
    analyze_regions,
    analyze_monthly_sales,
)


def create_valid_dataset():
    """Create a small valid dataset for testing."""

    return pd.DataFrame({
        "order_id": ["ORD-001"],
        "order_date": ["2023-03-22"],
        "ship_date": ["2023-03-25"],
        "ship_mode": ["Standard Class"],
        "customer_id": ["CUST-001"],
        "customer_name": ["Alex Smith"],
        "segment": ["Consumer"],
        "region": ["West"],
        "state": ["California"],
        "city": ["Los Angeles"],
        "category": ["Furniture"],
        "sub_category": ["Furnishings"],
        "product_name": ["Desk Lamp"],
        "quantity": [2],
        "unit_price": [100.0],
        "discount": [0.1],
        "sales": [180.0],
        "cost": [120.0],
        "profit": [60.0],
    })


def save_test_dataset(tmp_path, df):
    """Save a temporary CSV file for testing."""

    file_path = tmp_path / "test_dataset.csv"

    df.to_csv(
        file_path,
        index=False,
        encoding="utf-8",
    )

    return file_path


def test_load_data_reads_processed_dataset():
    """Test loading of the actual processed dataset."""

    df = load_data()

    assert df.shape == (10000, 19)
    assert round(df["sales"].sum(), 2) == 9998409.55
    assert round(df["profit"].sum(), 2) == 2320858.96
    assert (df["profit"] < 0).sum() == 853


def test_load_data_converts_data_types(tmp_path):
    """Test that dates and numeric columns have correct types."""

    file_path = save_test_dataset(
        tmp_path,
        create_valid_dataset(),
    )

    df = load_data(file_path)

    assert pd.api.types.is_datetime64_any_dtype(
        df["order_date"]
    )

    assert pd.api.types.is_datetime64_any_dtype(
        df["ship_date"]
    )

    assert df["quantity"].dtype == np.dtype("int64")

    assert pd.api.types.is_float_dtype(df["sales"])


def test_load_data_raises_for_missing_file(tmp_path):
    """Test behavior when the input file does not exist."""

    file_path = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        load_data(file_path)


def test_load_data_rejects_missing_columns(tmp_path):
    """Test rejection of datasets with missing columns."""

    df = create_valid_dataset()
    df = df.drop(columns=["city"])

    file_path = save_test_dataset(tmp_path, df)

    with pytest.raises(ValueError, match="Invalid dataset columns"):
        load_data(file_path)


def test_load_data_rejects_missing_values(tmp_path):
    """Test rejection of datasets containing missing values."""

    df = create_valid_dataset()
    df.loc[0, "sales"] = np.nan

    file_path = save_test_dataset(tmp_path, df)

    with pytest.raises(ValueError, match="missing values"):
        load_data(file_path)


def test_load_data_rejects_invalid_dates(tmp_path):
    """Test rejection of invalid date values."""

    df = create_valid_dataset()
    df.loc[0, "order_date"] = "invalid-date"

    file_path = save_test_dataset(tmp_path, df)

    with pytest.raises(ValueError, match="invalid dates"):
        load_data(file_path)


def test_load_data_rejects_invalid_discounts(tmp_path):
    """Test rejection of discount values outside the valid range."""

    df = create_valid_dataset()
    df.loc[0, "discount"] = 1.5

    file_path = save_test_dataset(tmp_path, df)

    with pytest.raises(ValueError, match="Discount"):
        load_data(file_path)


def test_load_data_rejects_non_integer_quantity(tmp_path):
    """Test rejection of fractional quantity values."""

    df = create_valid_dataset()

    # Convert quantity to float before assigning a fractional value.
    df["quantity"] = df["quantity"].astype("float64")
    df.loc[0, "quantity"] = 2.5

    file_path = save_test_dataset(tmp_path, df)

    with pytest.raises(ValueError, match="integer"):
        load_data(file_path)


def test_load_data_preserves_negative_profit(tmp_path):
    """Test that valid negative profits are preserved."""

    df = create_valid_dataset()

    df.loc[0, "cost"] = 200.0
    df.loc[0, "profit"] = -20.0

    file_path = save_test_dataset(tmp_path, df)

    result = load_data(file_path)

    assert result.loc[0, "profit"] == -20.0


def create_statistics_dataset():
    """Create a small dataset with known statistical results."""

    return pd.DataFrame({
        "quantity": [1, 2, 2, 3],
        "unit_price": [10.0, 20.0, 20.0, 30.0],
        "discount": [0.0, 0.1, 0.1, 0.2],
        "sales": [100.0, 200.0, 200.0, 300.0],
        "cost": [60.0, 150.0, 150.0, 250.0],
        "profit": [40.0, 40.0, 50.0, 50.0],
    })


def test_calculate_descriptive_statistics_values():
    """Test correctness of descriptive statistical calculations."""

    df = create_statistics_dataset()

    result = calculate_descriptive_statistics(df)
    result = result.set_index("variable")

    assert result.loc["quantity", "count"] == 4
    assert result.loc["quantity", "mean"] == pytest.approx(2.0)
    assert result.loc["quantity", "median"] == pytest.approx(2.0)
    assert result.loc["quantity", "mode"] == "2"

    assert result.loc["quantity", "minimum"] == 1
    assert result.loc["quantity", "maximum"] == 3

    assert result.loc[
        "quantity", "variance_population"
    ] == pytest.approx(0.5)

    assert result.loc[
        "quantity", "standard_deviation_population"
    ] == pytest.approx(np.sqrt(0.5))

    assert result.loc["profit", "mean"] == pytest.approx(45.0)
    assert result.loc["profit", "median"] == pytest.approx(45.0)
    assert result.loc["profit", "mode"] == "40; 50"
    assert result.loc["profit", "number_of_modes"] == 2
    assert result.loc["profit", "mode_frequency"] == 2
    assert result.loc[
        "profit", "variance_population"
    ] == pytest.approx(25.0)
    assert result.loc[
        "profit", "standard_deviation_population"
    ] == pytest.approx(5.0)


def test_calculate_descriptive_statistics_without_mode():
    """Test handling of columns without repeated values."""

    df = create_valid_dataset()

    result = calculate_descriptive_statistics(df)
    quantity_result = result[
        result["variable"] == "quantity"
    ].iloc[0]

    assert pd.isna(quantity_result["mode"])
    assert quantity_result["number_of_modes"] == 0
    assert quantity_result["mode_frequency"] == 0


def test_calculate_descriptive_statistics_rejects_empty_data():
    """Test rejection of an empty DataFrame."""

    with pytest.raises(ValueError, match="empty"):
        calculate_descriptive_statistics(pd.DataFrame())


def test_calculate_descriptive_statistics_rejects_non_finite_values():
    """Test rejection of infinite numerical values."""

    df = create_valid_dataset()
    df["sales"] = np.inf

    with pytest.raises(ValueError, match="non-finite"):
        calculate_descriptive_statistics(df)
def test_export_results_creates_csv_without_index(tmp_path):
    """Test CSV export and verify that no index is saved."""

    df = create_statistics_dataset()

    results = calculate_descriptive_statistics(df)

    output_path = export_results(
        results,
        "descriptive_statistics.csv",
        output_dir=tmp_path,
    )

    assert output_path.is_file()

    exported = pd.read_csv(output_path)

    assert exported.shape == results.shape
    assert list(exported.columns) == list(results.columns)
    assert "Unnamed: 0" not in exported.columns

    quantity_result = exported[
        exported["variable"] == "quantity"
    ].iloc[0]

    assert quantity_result["mean"] == pytest.approx(2.0)

def create_correlation_dataset():
    """Create a dataset with known positive and negative correlations."""

    return pd.DataFrame({
        "sales": [1, 2, 3, 4, 5],
        "cost": [2, 4, 6, 8, 10],
        "profit": [10, 8, 6, 4, 2],
    })


def test_calculate_correlation_returns_correct_results():
    """Test Pearson and Spearman correlation calculations."""

    df = create_correlation_dataset()

    result = calculate_correlation(df)

    assert len(result) == 3

    sales_profit = result[
        (result["variable_x"] == "sales")
        & (result["variable_y"] == "profit")
    ].iloc[0]

    assert sales_profit["pearson_correlation"] == pytest.approx(-1.0)
    assert sales_profit["spearman_correlation"] == pytest.approx(-1.0)

    sales_cost = result[
        (result["variable_x"] == "sales")
        & (result["variable_y"] == "cost")
    ].iloc[0]

    assert sales_cost["pearson_correlation"] == pytest.approx(1.0)
    assert sales_cost["spearman_correlation"] == pytest.approx(1.0)

    assert (result["pearson_p_value"] >= 0).all()
    assert (result["pearson_p_value"] <= 1).all()
    assert (result["spearman_p_value"] >= 0).all()
    assert (result["spearman_p_value"] <= 1).all()


def test_calculate_correlation_rejects_missing_columns():
    """Test rejection of datasets with missing columns."""

    df = pd.DataFrame({
        "sales": [100, 200],
        "cost": [50, 100],
    })

    with pytest.raises(ValueError, match="Missing correlation columns"):
        calculate_correlation(df)



def test_calculate_correlation_rejects_non_finite_values():
    """Test rejection of infinite correlation values."""

    df = create_correlation_dataset()

    # Convert profit to float before assigning infinity.
    df["profit"] = df["profit"].astype("float64")
    df.loc[0, "profit"] = np.inf

    with pytest.raises(ValueError, match="non-finite"):
        calculate_correlation(df)


def test_calculate_correlation_rejects_constant_variables():
    """Test rejection of constant variables."""

    df = create_correlation_dataset()
    df["profit"] = 100

    with pytest.raises(ValueError, match="constant variables"):
        calculate_correlation(df)

def create_grouping_dataset():
    """Create a small dataset with known grouping results."""

    return pd.DataFrame({
        "order_id": [
            "ORD-001",
            "ORD-002",
            "ORD-003",
            "ORD-004",
        ],
        "customer_id": [
            "CUST-001",
            "CUST-002",
            "CUST-001",
            "CUST-003",
        ],
        "category": [
            "Technology",
            "Technology",
            "Furniture",
            "Furniture",
        ],
        "sub_category": [
            "Accessories",
            "Accessories",
            "Chairs",
            "Tables",
        ],
        "region": [
            "West",
            "West",
            "South",
            "South",
        ],
        "quantity": [2, 1, 3, 1],
        "discount": [0.1, 0.0, 0.2, 0.0],
        "sales": [180.0, 100.0, 240.0, 100.0],
        "cost": [120.0, 80.0, 200.0, 120.0],
        "profit": [60.0, 20.0, 40.0, -20.0],
    })

def test_analyze_categories_on_processed_dataset():
    """Test category analysis using the real processed dataset."""

    df = load_data()
    result = analyze_categories(df)

    category_results = result[
        result["analysis_level"] == "category"
    ]

    subcategory_results = result[
        result["analysis_level"] == "sub_category"
    ]

    assert len(result) == 17
    assert len(category_results) == 3
    assert len(subcategory_results) == 14

    assert category_results["total_sales"].sum() == pytest.approx(
        9998409.55, abs=0.01
    )

    assert category_results["total_profit"].sum() == pytest.approx(
        2320858.96, abs=0.01
    )

    assert subcategory_results["total_sales"].sum() == pytest.approx(
        9998409.55, abs=0.01
    )


def test_analyze_regions_on_processed_dataset():
    """Test regional analysis using the real processed dataset."""

    df = load_data()
    result = analyze_regions(df)

    assert len(result) == 4

    assert result["total_sales"].sum() == pytest.approx(
        9998409.55, abs=0.01
    )

    assert result["total_profit"].sum() == pytest.approx(
        2320858.96, abs=0.01
    )

    assert result["order_count"].sum() == 10000
    assert result["loss_order_count"].sum() == 853


def test_analyze_categories_calculates_group_metrics():
    """Test category and subcategory calculations on known data."""

    df = create_grouping_dataset()
    result = analyze_categories(df)

    categories = result[
        result["analysis_level"] == "category"
    ].set_index("category")

    assert len(result) == 5

    assert categories.loc[
        "Technology", "total_sales"
    ] == pytest.approx(280.0)

    assert categories.loc[
        "Technology", "total_profit"
    ] == pytest.approx(80.0)

    assert categories.loc[
        "Furniture", "total_sales"
    ] == pytest.approx(340.0)

    assert categories.loc[
        "Furniture", "total_profit"
    ] == pytest.approx(20.0)

    assert categories.loc[
        "Furniture", "loss_order_count"
    ] == 1

    assert categories.loc[
        "Furniture", "unique_customers"
    ] == 2


def test_analyze_regions_calculates_group_metrics():
    """Test regional calculations on known data."""

    df = create_grouping_dataset()
    result = analyze_regions(df).set_index("region")

    assert len(result) == 2

    assert result.loc[
        "West", "total_sales"
    ] == pytest.approx(280.0)

    assert result.loc[
        "South", "total_sales"
    ] == pytest.approx(340.0)

    assert result["total_profit"].sum() == pytest.approx(100.0)
    assert result["order_count"].sum() == 4
    assert result["loss_order_count"].sum() == 1


def test_analyze_categories_rejects_missing_columns():
    """Test rejection of missing grouping columns."""

    df = create_grouping_dataset()
    df = df.drop(columns=["customer_id"])

    with pytest.raises(ValueError, match="Missing grouping columns"):
        analyze_categories(df)


def test_analyze_regions_rejects_non_finite_values():
    """Test rejection of infinite numerical values."""

    df = create_grouping_dataset()
    df["sales"] = df["sales"].astype("float64")
    df.loc[0, "sales"] = np.inf

    with pytest.raises(ValueError, match="non-finite"):
        analyze_regions(df)


def test_analyze_categories_rejects_blank_group_values():
    """Test rejection of blank category names."""

    df = create_grouping_dataset()
    df.loc[0, "category"] = ""

    with pytest.raises(ValueError, match="blank values"):
        analyze_categories(df)

def create_monthly_analysis_dataset():
    """Create a small dataset with known monthly results."""

    return pd.DataFrame({
        "order_date": [
            "2023-01-15",
            "2023-02-15",
            "2023-03-15",
        ],
        "order_id": [
            "ORD-001",
            "ORD-002",
            "ORD-003",
        ],
        "quantity": [1, 2, 1],
        "sales": [100.0, 150.0, 120.0],
        "cost": [60.0, 90.0, 100.0],
        "profit": [40.0, 60.0, 20.0],
    })


def test_analyze_monthly_sales_on_processed_dataset():
    """Test monthly analysis using the real processed dataset."""

    df = load_data()
    result = analyze_monthly_sales(df)

    assert len(result) == 24

    assert result.iloc[0]["year_month"] == "2023-01"
    assert result.iloc[-1]["year_month"] == "2024-12"

    assert result["order_count"].sum() == 10000

    assert result["total_sales"].sum() == pytest.approx(
        9998409.55,
        abs=0.01,
    )

    assert result["total_profit"].sum() == pytest.approx(
        2320858.96,
        abs=0.01,
    )

    assert pd.isna(result.iloc[0]["sales_change_pct"])


def test_analyze_monthly_sales_calculates_percentage_changes():
    """Test month-over-month percentage calculations."""

    df = create_monthly_analysis_dataset()

    result = analyze_monthly_sales(df)

    assert len(result) == 3

    assert pd.isna(result.iloc[0]["sales_change_pct"])

    assert result.iloc[1]["sales_change_pct"] == pytest.approx(
        50.0
    )

    assert result.iloc[2]["sales_change_pct"] == pytest.approx(
        -20.0
    )


def test_analyze_monthly_sales_fills_missing_months():
    """Test generation of continuous monthly periods."""

    df = pd.DataFrame({
        "order_date": [
            "2023-01-15",
            "2023-03-15",
        ],
        "order_id": [
            "ORD-001",
            "ORD-002",
        ],
        "quantity": [1, 2],
        "sales": [100.0, 200.0],
        "cost": [60.0, 120.0],
        "profit": [40.0, 80.0],
    })

    result = analyze_monthly_sales(df)

    assert len(result) == 3

    assert result.iloc[1]["year_month"] == "2023-02"

    assert result.iloc[1]["order_count"] == 0
    assert result.iloc[1]["total_sales"] == 0.0
    assert result.iloc[1]["total_profit"] == 0.0

    # March follows a month with zero sales.
    assert pd.isna(result.iloc[2]["sales_change_pct"])


def test_analyze_monthly_sales_rejects_missing_columns():
    """Test rejection of datasets with missing columns."""

    df = create_monthly_analysis_dataset()
    df = df.drop(columns=["profit"])

    with pytest.raises(
        ValueError,
        match="Missing temporal analysis columns",
    ):
        analyze_monthly_sales(df)


def test_analyze_monthly_sales_rejects_invalid_dates():
    """Test rejection of invalid order dates."""

    df = create_monthly_analysis_dataset()
    df.loc[0, "order_date"] = "invalid-date"

    with pytest.raises(
        ValueError,
        match="Invalid order dates",
    ):
        analyze_monthly_sales(df)


def test_analyze_monthly_sales_rejects_non_finite_values():
    """Test rejection of infinite numerical values."""

    df = create_monthly_analysis_dataset()

    df["sales"] = df["sales"].astype("float64")
    df.loc[0, "sales"] = np.inf

    with pytest.raises(
        ValueError,
        match="non-finite",
    ):
        analyze_monthly_sales(df)


def test_analyze_monthly_sales_rejects_empty_data():
    """Test rejection of an empty DataFrame."""

    with pytest.raises(
        ValueError,
        match="empty",
    ):
        analyze_monthly_sales(pd.DataFrame())
