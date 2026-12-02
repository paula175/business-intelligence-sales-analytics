
"""Data processing module for the Business Intelligence Sales Analytics project."""

from pathlib import Path

import numpy as np
import pandas as pd


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]

RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw" / "sales_orders_raw.csv"
PROCESSED_DATA_PATH = PROJECT_ROOT / "data" / "processed" / "sales_orders_cleaned.csv"


# Required dataset columns
REQUIRED_COLUMNS = (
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
)


# Column groups
TEXT_COLUMNS = (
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
)

DATE_COLUMNS = (
    "order_date",
    "ship_date",
)

NUMERIC_COLUMNS = (
    "quantity",
    "unit_price",
    "discount",
    "sales",
    "cost",
    "profit",
)


# Validation settings
DATE_FORMAT = "%Y-%m-%d"
FINANCIAL_TOLERANCE = 0.01
FLOATING_POINT_ALLOWANCE = 1e-9

def load_data(file_path: str | Path = RAW_DATA_PATH) -> pd.DataFrame:
    """Load the source CSV and validate its required columns."""
    file_path = Path(file_path)

    if not file_path.is_file():
        raise FileNotFoundError(f"Dataset file not found: {file_path}")

    try:
        df = pd.read_csv(
            file_path,
            dtype="string",
            encoding="utf-8",
            keep_default_na=False,
        )
    except (OSError, UnicodeError, pd.errors.ParserError,
            pd.errors.EmptyDataError) as exc:
        raise ValueError(f"Unable to read dataset: {file_path}") from exc

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {', '.join(missing_columns)}"
        )

    if df.empty:
        raise ValueError("The dataset contains no records.")

    return df.loc[:, list(REQUIRED_COLUMNS)].copy()



def analyze_data_quality(df: pd.DataFrame) -> dict:
    """Calculate basic data quality indicators."""
    missing_mask = df.isna()

    blank_mask = df.apply(
        lambda column: column.astype("string").str.strip().eq("").fillna(False)
    )

    invalid_mask = missing_mask | blank_mask

    return {
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "total_cells": df.size,
        "missing_values": int(missing_mask.sum().sum()),
        "blank_values": int(blank_mask.sum().sum()),
        "rows_with_missing_or_blank_values": int(
            invalid_mask.any(axis=1).sum()
        ),
        "missing_or_blank_by_column": {
            column: int(invalid_mask[column].sum())
            for column in df.columns
        },
        "duplicate_rows": int(df.duplicated().sum()),
        "duplicate_order_ids": int(df["order_id"].duplicated().sum()),
        "unique_order_ids": int(df["order_id"].nunique()),
        "unique_customer_ids": int(df["customer_id"].nunique()),
    }



def clean_missing_and_text_values(
    df: pd.DataFrame,
) -> tuple[pd.DataFrame, dict]:
    """Normalize text values and remove incomplete records."""
    cleaned = df.copy()

    trimmed_values = 0

    for column in TEXT_COLUMNS:
        original = cleaned[column].astype("string")
        normalized = original.str.strip()

        trimmed_values += int(
            original.ne(normalized).fillna(False).sum()
        )

        cleaned[column] = normalized

    quality = analyze_data_quality(cleaned)

    missing_mask = cleaned.isna()

    blank_mask = cleaned.apply(
        lambda column: column.astype("string").str.strip().eq("").fillna(False)
    )

    invalid_rows = (missing_mask | blank_mask).any(axis=1)

    report = {
        "input_rows": len(cleaned),
        "trimmed_text_values": trimmed_values,
        "missing_values": quality["missing_values"],
        "blank_values": quality["blank_values"],
        "missing_or_blank_by_column": quality["missing_or_blank_by_column"],
        "removed_rows": int(invalid_rows.sum()),
        "output_rows": int((~invalid_rows).sum()),
    }

    cleaned = cleaned.loc[~invalid_rows].copy()

    return cleaned.reset_index(drop=True), report



def convert_and_validate_dates(
    df: pd.DataFrame,
) -> tuple[pd.DataFrame, dict]:
    """Convert date columns and remove records with invalid dates."""
    cleaned = df.copy()

    invalid_dates_by_column = {}

    for column in DATE_COLUMNS:
        values = cleaned[column].astype("string").str.strip()

        valid_format = values.str.fullmatch(
            r"\d{4}-\d{2}-\d{2}"
        ).fillna(False)

        cleaned[column] = pd.to_datetime(
            values.where(valid_format),
            format=DATE_FORMAT,
            errors="coerce",
        )

        invalid_dates_by_column[column] = int(
            cleaned[column].isna().sum()
        )

    invalid_dates = cleaned[list(DATE_COLUMNS)].isna().any(axis=1)

    invalid_date_order = (
        cleaned["ship_date"] < cleaned["order_date"]
    )

    invalid_rows = invalid_dates | invalid_date_order

    report = {
        "input_rows": len(cleaned),
        "invalid_dates_by_column": invalid_dates_by_column,
        "rows_with_invalid_dates": int(invalid_dates.sum()),
        "ship_before_order": int(invalid_date_order.sum()),
        "removed_rows": int(invalid_rows.sum()),
        "output_rows": int((~invalid_rows).sum()),
    }

    cleaned = cleaned.loc[~invalid_rows].copy()

    return cleaned.reset_index(drop=True), report



def convert_numeric_values(
    df: pd.DataFrame,
) -> tuple[pd.DataFrame, dict]:
    """Convert numeric columns and remove non-numeric or non-finite records."""
    cleaned = df.copy()

    invalid_numeric_by_column = {}

    for column in NUMERIC_COLUMNS:
        values = cleaned[column].astype("string").str.strip()

        converted = pd.to_numeric(
            values,
            errors="coerce",
        ).astype("float64")

        invalid_values = ~np.isfinite(converted)

        invalid_numeric_by_column[column] = int(
            invalid_values.sum()
        )

        cleaned[column] = converted

    invalid_rows = ~np.isfinite(
        cleaned[list(NUMERIC_COLUMNS)]
    ).all(axis=1)

    report = {
        "input_rows": len(cleaned),
        "invalid_numeric_by_column": invalid_numeric_by_column,
        "rows_with_invalid_numeric_values": int(invalid_rows.sum()),
        "removed_rows": int(invalid_rows.sum()),
        "output_rows": int((~invalid_rows).sum()),
    }

    cleaned = cleaned.loc[~invalid_rows].copy()

    return cleaned.reset_index(drop=True), report



def remove_duplicates_and_validate_ids(
    df: pd.DataFrame,
) -> tuple[pd.DataFrame, dict]:
    """Remove identical records and reject conflicting order IDs."""
    cleaned = df.copy()

    duplicate_rows = int(cleaned.duplicated().sum())

    cleaned = cleaned.drop_duplicates(keep="first").copy()

    conflicting_ids = cleaned.loc[
        cleaned["order_id"].duplicated(keep=False),
        "order_id",
    ].unique()

    if len(conflicting_ids) > 0:
        raise ValueError(
            "Conflicting duplicate order IDs: "
            + ", ".join(sorted(conflicting_ids))
        )

    report = {
        "input_rows": len(df),
        "duplicate_rows": duplicate_rows,
        "conflicting_order_ids": 0,
        "removed_rows": duplicate_rows,
        "output_rows": len(cleaned),
        "unique_order_ids": int(cleaned["order_id"].nunique()),
    }

    return cleaned.reset_index(drop=True), report



def validate_numeric_constraints(
    df: pd.DataFrame,
) -> tuple[pd.DataFrame, dict]:
    """Validate numeric business rules and enforce integer quantities."""
    cleaned = df.copy()

    invalid_quantity = (
        (cleaned["quantity"] <= 0)
        | (cleaned["quantity"] % 1 != 0)
        | (cleaned["quantity"] >= 2**63)
    )

    invalid_unit_price = cleaned["unit_price"] <= 0

    invalid_discount = (
        (cleaned["discount"] < 0)
        | (cleaned["discount"] > 1)
    )

    invalid_sales = cleaned["sales"] < 0
    invalid_cost = cleaned["cost"] < 0

    non_finite_rows = ~np.isfinite(
        cleaned[list(NUMERIC_COLUMNS)]
    ).all(axis=1)

    invalid_rows = (
        invalid_quantity
        | invalid_unit_price
        | invalid_discount
        | invalid_sales
        | invalid_cost
        | non_finite_rows
    )

    report = {
        "input_rows": len(cleaned),
        "invalid_quantity": int(invalid_quantity.sum()),
        "invalid_unit_price": int(invalid_unit_price.sum()),
        "invalid_discount": int(invalid_discount.sum()),
        "invalid_sales": int(invalid_sales.sum()),
        "invalid_cost": int(invalid_cost.sum()),
        "non_finite_rows": int(non_finite_rows.sum()),
        "removed_rows": int(invalid_rows.sum()),
        "output_rows": int((~invalid_rows).sum()),
    }

    cleaned = cleaned.loc[~invalid_rows].copy()

    cleaned["quantity"] = cleaned["quantity"].astype("int64")

    report["negative_profit_rows_preserved"] = int(
        (cleaned["profit"] < 0).sum()
    )

    return cleaned.reset_index(drop=True), report



def validate_financial_consistency(
    df: pd.DataFrame,
) -> tuple[pd.DataFrame, dict]:
    """Validate sales and profit calculations within the allowed tolerance."""
    cleaned = df.copy()

    expected_sales = (
        cleaned["quantity"]
        * cleaned["unit_price"]
        * (1 - cleaned["discount"])
    )

    expected_profit = cleaned["sales"] - cleaned["cost"]

    sales_error = (
        cleaned["sales"] - expected_sales
    ).abs()

    profit_error = (
        cleaned["profit"] - expected_profit
    ).abs()

    tolerance = FINANCIAL_TOLERANCE + FLOATING_POINT_ALLOWANCE

    invalid_sales = (
        (sales_error > tolerance)
        | ~np.isfinite(sales_error)
    )

    invalid_profit = (
        (profit_error > tolerance)
        | ~np.isfinite(profit_error)
    )

    invalid_rows = invalid_sales | invalid_profit

    report = {
        "input_rows": len(cleaned),
        "financial_tolerance": FINANCIAL_TOLERANCE,
        "max_sales_deviation": (
            float(sales_error.max()) if not cleaned.empty else 0.0
        ),
        "max_profit_deviation": (
            float(profit_error.max()) if not cleaned.empty else 0.0
        ),
        "inconsistent_sales_rows": int(invalid_sales.sum()),
        "inconsistent_profit_rows": int(invalid_profit.sum()),
        "removed_rows": int(invalid_rows.sum()),
        "output_rows": int((~invalid_rows).sum()),
    }

    cleaned = cleaned.loc[~invalid_rows].copy()

    report["negative_profit_rows_preserved"] = int(
        (cleaned["profit"] < 0).sum()
    )

    return cleaned.reset_index(drop=True), report



def validate_categorical_consistency(
    df: pd.DataFrame,
) -> dict:
    """Validate product hierarchy and customer identity consistency."""
    relationships = (
        ("sub_category", "category"),
        ("product_name", "sub_category"),
        ("customer_id", "customer_name"),
    )

    report = {
        "input_rows": len(df),
    }

    conflicts = []

    for source_column, target_column in relationships:
        unique_counts = (
            df.groupby(source_column)[target_column].nunique()
        )

        conflicting_values = unique_counts[
            unique_counts > 1
        ].index.tolist()

        relationship = f"{source_column}_to_{target_column}"

        report[relationship] = {
            "unique_source_values": len(unique_counts),
            "conflicting_values": len(conflicting_values),
        }

        if conflicting_values:
            conflicts.append(
                f"{source_column} -> {target_column}: "
                + ", ".join(sorted(conflicting_values))
            )

    if conflicts:
        raise ValueError(
            "Inconsistent categorical relationships: "
            + "; ".join(conflicts)
        )

    report["total_conflicts"] = 0

    return report



def export_processed_data(
    df: pd.DataFrame,
    output_path: str | Path = PROCESSED_DATA_PATH,
    *,
    source_path: str | Path = RAW_DATA_PATH,
) -> Path:
    """Export processed data without overwriting the source dataset."""
    output_path = Path(output_path).resolve()

    protected_paths = (
        RAW_DATA_PATH.resolve(),
        Path(source_path).resolve(),
    )

    for protected_path in protected_paths:
        if output_path == protected_path:
            raise ValueError(
                "The output path must not overwrite the source dataset."
            )

        if output_path.exists() and protected_path.exists():
            if output_path.samefile(protected_path):
                raise ValueError(
                    "The output path must not overwrite the source dataset."
                )

    if df.empty:
        raise ValueError("Cannot export an empty dataset.")

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            "Cannot export dataset with missing columns: "
            + ", ".join(missing_columns)
        )

    output_path.parent.mkdir(parents=True, exist_ok=True)

    df.loc[:, list(REQUIRED_COLUMNS)].to_csv(
        output_path,
        index=False,
        encoding="utf-8",
        sep=",",
        decimal=".",
        date_format=DATE_FORMAT,
        lineterminator="\n",
    )

    return output_path



def process_data(
    input_path: str | Path = RAW_DATA_PATH,
    output_path: str | Path = PROCESSED_DATA_PATH,
) -> tuple[pd.DataFrame, dict]:
    """Execute the complete data processing pipeline."""
    raw_data = load_data(input_path)

    report = {
        "input_path": str(Path(input_path).resolve()),
        "initial_quality": analyze_data_quality(raw_data),
        "processing_steps": {},
    }

    steps = report["processing_steps"]

    cleaned, steps["missing_and_text"] = (
        clean_missing_and_text_values(raw_data)
    )

    cleaned, steps["duplicates_and_ids"] = (
        remove_duplicates_and_validate_ids(cleaned)
    )

    cleaned, steps["date_validation"] = (
        convert_and_validate_dates(cleaned)
    )

    cleaned, steps["numeric_conversion"] = (
        convert_numeric_values(cleaned)
    )

    cleaned, steps["numeric_validation"] = (
        validate_numeric_constraints(cleaned)
    )

    cleaned, steps["financial_validation"] = (
        validate_financial_consistency(cleaned)
    )

    if cleaned.empty:
        raise ValueError(
            "No valid records remain after data processing."
        )

    steps["categorical_validation"] = (
        validate_categorical_consistency(cleaned)
    )

    report["final_quality"] = analyze_data_quality(cleaned)

    report["summary"] = {
        "input_rows": len(raw_data),
        "output_rows": len(cleaned),
        "removed_rows": len(raw_data) - len(cleaned),
        "retention_percentage": round(
            len(cleaned) / len(raw_data) * 100, 2
        ),
        "negative_profit_rows_preserved": int(
            (cleaned["profit"] < 0).sum()
        ),
    }

    exported_path = export_processed_data(
        cleaned,
        output_path,
        source_path=input_path,
    )

    report["output_path"] = str(exported_path)

    return cleaned, report



if __name__ == "__main__":
    from pprint import pprint

    _, processing_report = process_data()

    pprint(processing_report, sort_dicts=False)
