import hashlib

import pandas as pd
import pytest

from src.data_processing import (
    RAW_DATA_PATH,
    REQUIRED_COLUMNS,
    load_data,
    analyze_data_quality,
    clean_missing_and_text_values,
    remove_duplicates_and_validate_ids,
    convert_and_validate_dates,
    convert_numeric_values,
    validate_numeric_constraints,
    validate_financial_consistency,
    validate_categorical_consistency,
    export_processed_data,
    process_data,
)


# 1. Data loading


def test_load_valid_dataset():
    df = load_data(RAW_DATA_PATH)

    assert df.shape == (10000, 19)
    assert list(df.columns) == list(REQUIRED_COLUMNS)


def test_load_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_data(tmp_path / "missing.csv")


def test_load_missing_columns(tmp_path):
    file_path = tmp_path / "invalid.csv"

    pd.DataFrame({
        "order_id": ["SO-001"],
        "sales": [100.0],
    }).to_csv(file_path, index=False)

    with pytest.raises(ValueError, match="Missing required columns"):
        load_data(file_path)


def test_load_empty_dataset(tmp_path):
    file_path = tmp_path / "empty.csv"

    pd.DataFrame(columns=REQUIRED_COLUMNS).to_csv(
        file_path, index=False
    )

    with pytest.raises(ValueError, match="no records"):
        load_data(file_path)


# 2. Data quality and cleaning


def test_analyze_data_quality():
    df = load_data(RAW_DATA_PATH)

    report = analyze_data_quality(df)

    assert report["total_rows"] == 10000
    assert report["total_columns"] == 19
    assert report["missing_values"] == 0
    assert report["blank_values"] == 0
    assert report["duplicate_rows"] == 0
    assert report["duplicate_order_ids"] == 0


def test_clean_missing_and_blank_values():
    df = load_data(RAW_DATA_PATH).head(5).copy()

    df.loc[0, "customer_name"] = pd.NA
    df.loc[1, "city"] = "   "

    cleaned, report = clean_missing_and_text_values(df)

    assert len(cleaned) == 3
    assert report["removed_rows"] == 2
    assert report["missing_values"] == 1
    assert report["blank_values"] == 1


def test_trim_text_values():
    df = load_data(RAW_DATA_PATH).head(5).copy()
    df.loc[0, "region"] = "  South  "

    cleaned, report = clean_missing_and_text_values(df)

    assert cleaned.loc[0, "region"] == "South"
    assert report["trimmed_text_values"] == 1
    assert report["removed_rows"] == 0


def test_cleaning_preserves_original_dataframe():
    df = load_data(RAW_DATA_PATH).head(5).copy()
    df.loc[0, "city"] = "   "

    original = df.copy(deep=True)

    clean_missing_and_text_values(df)

    pd.testing.assert_frame_equal(df, original)


# 3. Duplicate records


def test_remove_exact_duplicates():
    df = load_data(RAW_DATA_PATH).head(5).copy()

    df = pd.concat(
        [df, df.iloc[[0, 2]]],
        ignore_index=True,
    )

    cleaned, report = remove_duplicates_and_validate_ids(df)

    assert len(cleaned) == 5
    assert report["duplicate_rows"] == 2
    assert report["removed_rows"] == 2
    assert cleaned["order_id"].is_unique


def test_reject_conflicting_order_ids():
    df = load_data(RAW_DATA_PATH).head(5).copy()

    conflicting_row = df.iloc[[0]].copy()
    conflicting_row["sales"] = "999999.99"

    df = pd.concat(
        [df, conflicting_row],
        ignore_index=True,
    )

    with pytest.raises(
        ValueError, match="Conflicting duplicate order IDs"
    ):
        remove_duplicates_and_validate_ids(df)


# 4. Date validation


def test_convert_valid_dates():
    df = load_data(RAW_DATA_PATH).head(5).copy()

    cleaned, report = convert_and_validate_dates(df)

    assert len(cleaned) == 5
    assert report["removed_rows"] == 0

    assert pd.api.types.is_datetime64_any_dtype(
        cleaned["order_date"]
    )
    assert pd.api.types.is_datetime64_any_dtype(
        cleaned["ship_date"]
    )


def test_remove_invalid_dates():
    df = load_data(RAW_DATA_PATH).head(5).copy()

    df.loc[0, "order_date"] = "2024-02-30"
    df.loc[1, "order_date"] = "15/03/2024"
    df.loc[2, "ship_date"] = "invalid"

    cleaned, report = convert_and_validate_dates(df)

    assert len(cleaned) == 2
    assert report["removed_rows"] == 3
    assert report["rows_with_invalid_dates"] == 3


def test_remove_ship_date_before_order_date():
    df = load_data(RAW_DATA_PATH).head(5).copy()

    df.loc[0, "ship_date"] = "2020-01-01"

    cleaned, report = convert_and_validate_dates(df)

    assert len(cleaned) == 4
    assert report["ship_before_order"] == 1
    assert report["removed_rows"] == 1


# 5. Numeric conversion and validation


def test_convert_valid_numeric_values():
    df = load_data(RAW_DATA_PATH).head(5).copy()

    cleaned, report = convert_numeric_values(df)

    assert len(cleaned) == 5
    assert report["removed_rows"] == 0

    for column in (
        "quantity",
        "unit_price",
        "discount",
        "sales",
        "cost",
        "profit",
    ):
        assert pd.api.types.is_numeric_dtype(cleaned[column])


def test_remove_invalid_numeric_values():
    df = load_data(RAW_DATA_PATH).head(5).copy()

    df.loc[0, "quantity"] = "abc"
    df.loc[1, "unit_price"] = "inf"
    df.loc[2, "sales"] = "-inf"
    df.loc[3, "profit"] = "NaN"

    cleaned, report = convert_numeric_values(df)

    assert len(cleaned) == 1
    assert report["removed_rows"] == 4
    assert report["rows_with_invalid_numeric_values"] == 4


def test_validate_numeric_constraints():
    df = load_data(RAW_DATA_PATH).head(10).copy()
    df, _ = convert_numeric_values(df)

    df.loc[0, "quantity"] = 0
    df.loc[1, "quantity"] = 2.5
    df.loc[2, "unit_price"] = -10
    df.loc[3, "discount"] = 1.5
    df.loc[4, "discount"] = -0.1
    df.loc[5, "sales"] = -100
    df.loc[6, "cost"] = -50
    df.loc[7, "profit"] = float("inf")
    df.loc[8, "profit"] = -100
    df.loc[9, "profit"] = 100

    cleaned, report = validate_numeric_constraints(df)

    assert len(cleaned) == 2
    assert report["removed_rows"] == 8
    assert report["invalid_quantity"] == 2
    assert report["invalid_unit_price"] == 1
    assert report["invalid_discount"] == 2
    assert report["invalid_sales"] == 1
    assert report["invalid_cost"] == 1
    assert report["non_finite_rows"] == 1

    assert str(cleaned["quantity"].dtype) == "int64"
    assert report["negative_profit_rows_preserved"] == 1


# 6. Financial consistency


def test_validate_original_financial_data():
    df = load_data(RAW_DATA_PATH)
    df, _ = convert_numeric_values(df)
    df, _ = validate_numeric_constraints(df)

    cleaned, report = validate_financial_consistency(df)

    assert len(cleaned) == 10000
    assert report["removed_rows"] == 0
    assert report["inconsistent_sales_rows"] == 0
    assert report["inconsistent_profit_rows"] == 0
    assert report["negative_profit_rows_preserved"] == 853


def test_remove_inconsistent_financial_records():
    df = load_data(RAW_DATA_PATH).head(5).copy()
    df, _ = convert_numeric_values(df)

    df.loc[0, "sales"] += 100
    df.loc[0, "profit"] += 100
    df.loc[1, "profit"] += 50
    df.loc[2, "sales"] += 200

    cleaned, report = validate_financial_consistency(df)

    assert len(cleaned) == 2
    assert report["removed_rows"] == 3
    assert report["inconsistent_sales_rows"] == 2
    assert report["inconsistent_profit_rows"] == 2


def test_financial_rounding_tolerance():
    df = load_data(RAW_DATA_PATH).head(5).copy()
    df, _ = convert_numeric_values(df)

    df["sales"] = (
        df["quantity"]
        * df["unit_price"]
        * (1 - df["discount"])
    )

    df["profit"] = df["sales"] - df["cost"]

    df["profit"] += [0, 0.005, 0.01, 0.011, 0.02]

    cleaned, report = validate_financial_consistency(df)

    assert len(cleaned) == 3
    assert report["removed_rows"] == 2
    assert report["inconsistent_profit_rows"] == 2


# 7. Categorical consistency


def test_validate_original_categorical_data():
    df = load_data(RAW_DATA_PATH)

    report = validate_categorical_consistency(df)

    assert report["total_conflicts"] == 0


def test_reject_inconsistent_product_hierarchy():
    df = load_data(RAW_DATA_PATH).head(5).copy()

    conflicting_row = df.iloc[[0]].copy()
    conflicting_row["category"] = "Invalid Category"

    df = pd.concat(
        [df, conflicting_row],
        ignore_index=True,
    )

    with pytest.raises(
        ValueError, match="Inconsistent categorical relationships"
    ):
        validate_categorical_consistency(df)


def test_reject_inconsistent_customer_data():
    df = load_data(RAW_DATA_PATH).head(5).copy()

    conflicting_row = df.iloc[[0]].copy()
    conflicting_row["customer_name"] = "Invalid Customer Name"

    df = pd.concat(
        [df, conflicting_row],
        ignore_index=True,
    )

    with pytest.raises(
        ValueError, match="Inconsistent categorical relationships"
    ):
        validate_categorical_consistency(df)


# 8. CSV export


def test_export_processed_data(tmp_path):
    df = load_data(RAW_DATA_PATH).head(5).copy()
    df, _ = convert_and_validate_dates(df)
    df, _ = convert_numeric_values(df)
    df, _ = validate_numeric_constraints(df)

    output_path = tmp_path / "processed.csv"

    result = export_processed_data(df, output_path)

    assert result == output_path.resolve()
    assert output_path.exists()

    exported = pd.read_csv(output_path)

    assert exported.shape == (5, 19)
    assert list(exported.columns) == list(REQUIRED_COLUMNS)


def test_reject_empty_export(tmp_path):
    df = pd.DataFrame(columns=REQUIRED_COLUMNS)

    with pytest.raises(ValueError, match="empty dataset"):
        export_processed_data(df, tmp_path / "empty.csv")


def test_prevent_source_overwrite(tmp_path):
    source_path = tmp_path / "source.csv"

    df = load_data(RAW_DATA_PATH).head(5).copy()
    df.to_csv(source_path, index=False)

    original_content = source_path.read_bytes()

    with pytest.raises(ValueError, match="must not overwrite"):
        export_processed_data(
            df,
            source_path,
            source_path=source_path,
        )

    assert source_path.read_bytes() == original_content


# 9. Complete ETL pipeline


def test_process_original_dataset(tmp_path):
    output_path = tmp_path / "processed.csv"

    original_hash = hashlib.sha256(
        RAW_DATA_PATH.read_bytes()
    ).hexdigest()

    cleaned, report = process_data(
        RAW_DATA_PATH,
        output_path,
    )

    assert cleaned.shape == (10000, 19)
    assert report["summary"]["removed_rows"] == 0
    assert report["summary"]["retention_percentage"] == 100.0
    assert report["summary"]["negative_profit_rows_preserved"] == 853

    assert output_path.exists()

    assert cleaned["sales"].sum() == pytest.approx(
        9998409.55, rel=0, abs=0.01
    )
    assert cleaned["cost"].sum() == pytest.approx(
        7677550.59, rel=0, abs=0.01
    )
    assert cleaned["profit"].sum() == pytest.approx(
        2320858.96, rel=0, abs=0.01
    )
    assert cleaned["quantity"].sum() == 47050

    current_hash = hashlib.sha256(
        RAW_DATA_PATH.read_bytes()
    ).hexdigest()

    assert original_hash == current_hash


def test_process_dataset_with_invalid_records(tmp_path):
    df = load_data(RAW_DATA_PATH).head(10).copy()

    df.loc[0, "customer_name"] = ""
    df.loc[1, "order_date"] = "2024-02-30"
    df.loc[2, "quantity"] = "abc"
    df.loc[3, "unit_price"] = "-10"
    df.loc[4, "profit"] = "999999.99"

    df = pd.concat(
        [df, df.iloc[[5]]],
        ignore_index=True,
    )

    input_path = tmp_path / "invalid.csv"
    output_path = tmp_path / "processed.csv"

    df.to_csv(input_path, index=False)

    cleaned, report = process_data(
        input_path,
        output_path,
    )

    assert len(cleaned) == 5
    assert report["summary"]["input_rows"] == 11
    assert report["summary"]["output_rows"] == 5
    assert report["summary"]["removed_rows"] == 6

    assert output_path.exists()


def test_reject_dataset_without_valid_records(tmp_path):
    df = load_data(RAW_DATA_PATH).head(5).copy()
    df["quantity"] = "0"

    input_path = tmp_path / "invalid.csv"
    output_path = tmp_path / "processed.csv"

    df.to_csv(input_path, index=False)

    with pytest.raises(
        ValueError, match="No valid records remain"
    ):
        process_data(input_path, output_path)

    assert not output_path.exists()


def test_processing_is_reproducible(tmp_path):
    first_output = tmp_path / "first.csv"
    second_output = tmp_path / "second.csv"

    process_data(RAW_DATA_PATH, first_output)
    process_data(RAW_DATA_PATH, second_output)

    assert first_output.read_bytes() == second_output.read_bytes()