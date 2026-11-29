"""Data tests for orders_clean.csv. Run: python test_orders.py  (or pytest)"""
from pathlib import Path
import pandas as pd

assignment_dir = Path(__file__).resolve().parent
df = pd.read_csv(assignment_dir / "data/processed/orders_clean.csv", parse_dates=["order_date"])


def test_row_count_unchanged():              # no row deleted without a reason
    assert len(df) == 200

def test_order_id_unique():                  # uniqueness
    assert df["order_id"].is_unique

def test_city_categories():                  # category check (consistency)
    assert set(df["city"].dropna()) <= {"Karachi", "Lahore", "Islamabad"}

def test_category_values():                  # category check (validity)
    assert set(df["category"].dropna()) <= {"Electronics", "Fashion", "Home", "Grocery"}

def test_quantity_range():                   # range check
    assert df["quantity"].dropna().between(1, 20).all()

def test_unit_price_range():                 # range check
    assert df["unit_price"].dropna().between(1, 100_000).all()

def test_dates_valid_and_not_future():       # validity / timeliness
    d = df["order_date"].dropna()
    assert (d <= pd.Timestamp.today()).all() and (d >= "2026-01-01").all()

def test_numeric_dtypes():                   # no text left in number columns
    assert pd.api.types.is_numeric_dtype(df["quantity"])
    assert pd.api.types.is_numeric_dtype(df["unit_price"])

def test_no_disguised_missing():             # no 'N/A' or '?' left anywhere
    bad = {"n/a", "na", "?", "null", "none", ""}
    for c in ["city", "category", "customer_id"]:
        assert not df[c].astype(str).str.strip().str.lower().isin(bad).any()

def test_redundant_columns_gone():
    assert "customer_ref" not in df.columns and "status" not in df.columns

def test_output_columns():
    assert list(df.columns) == [
        "order_id",
        "customer_id",
        "city",
        "category",
        "quantity",
        "unit_price",
        "order_date",
        "notes",
        "flag_malformed_row",
        "flag_price_outlier",
        "flag_possible_duplicate",
    ]

def test_flags_are_boolean():
    for c in ["flag_malformed_row", "flag_price_outlier", "flag_possible_duplicate"]:
        assert df[c].dtype == bool


if __name__ == "__main__":
    tests = [f for n, f in list(globals().items()) if n.startswith("test_")]
    for t in tests:
        t(); print("PASS", t.__name__)
    print(f"\nAll {len(tests)} tests passed.")
