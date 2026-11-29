import csv
import hashlib
from pathlib import Path

import pandas as pd


COLUMNS = [
    "order_id",
    "customer_id",
    "customer_ref",
    "city",
    "category",
    "quantity",
    "unit_price",
    "order_date",
    "status",
    "notes",
]
NUMERIC_COLUMNS = ["quantity", "unit_price"]
MISSING_MARKERS = {"", "N/A", "?"}
OUTPUT_COLUMNS = [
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


def add_issue(issues, order_id, issue, evidence, decision):
    issues.append(
        {
            "order_id": order_id,
            "issue": issue,
            "evidence": evidence,
            "decision": decision,
        }
    )


def main() -> None:
    assignment_dir = Path(__file__).resolve().parent
    raw_path = assignment_dir / "data" / "raw" / "orders.csv"
    output_path = assignment_dir / "data" / "processed" / "orders_clean.csv"
    issue_path = assignment_dir / "data" / "processed" / "issue_report.csv"

    raw_hash = hashlib.sha256(raw_path.read_bytes()).hexdigest()
    records = []
    issues = []
    malformed_rows = []

    with raw_path.open("r", newline="", encoding="utf-8-sig") as raw_file:
        reader = csv.reader(raw_file)
        header = next(reader, None)
        if header != COLUMNS:
            raise ValueError(f"Unexpected CSV header: {header}")

        for row in reader:
            field_count = len(row)
            malformed_rows.append(field_count != len(COLUMNS))
            values = (row + [""] * len(COLUMNS))[: len(COLUMNS)]
            record = dict(zip(COLUMNS, values))
            records.append(record)
            order_id = record["order_id"]

            if field_count < len(COLUMNS):
                add_issue(
                    issues,
                    order_id,
                    "short row",
                    f"{field_count} fields instead of {len(COLUMNS)}",
                    "kept row; absent fields left missing",
                )
            elif field_count > len(COLUMNS):
                add_issue(
                    issues,
                    order_id,
                    "extra field",
                    repr(row[len(COLUMNS) :]),
                    "kept expected fields; recorded extra value here",
                )

            if record["order_date"] == "":
                add_issue(
                    issues,
                    order_id,
                    "missing order date",
                    "blank order_date",
                    "left missing; no value guessed",
                )
            if record["status"] == "":
                add_issue(
                    issues,
                    order_id,
                    "missing status",
                    "blank status",
                    "left missing; status column is dropped as constant",
                )
            if record["notes"] == "":
                add_issue(
                    issues,
                    order_id,
                    "blank notes",
                    "blank notes",
                    "left blank; no note value guessed",
                )

    if not records:
        raise ValueError(f"No order rows found in {raw_path}")
    if hashlib.sha256(raw_path.read_bytes()).hexdigest() != raw_hash:
        raise RuntimeError(f"Raw input changed while it was being read: {raw_path}")

    df = pd.DataFrame(records, columns=COLUMNS)
    df["flag_malformed_row"] = pd.Series(malformed_rows, dtype=bool)

    df["city"] = df["city"].str.strip().replace(
        {"KHI": "Karachi", "karachi": "Karachi"}
    )
    for column in NUMERIC_COLUMNS:
        raw_values = df[column].astype("string").str.strip()
        numeric_values = pd.to_numeric(
            raw_values.mask(raw_values.str.upper().isin(MISSING_MARKERS), pd.NA),
            errors="coerce",
        )
        for position in numeric_values.index[numeric_values.isna()]:
            add_issue(
                issues,
                df.loc[position, "order_id"],
                f"invalid or missing {column}",
                repr(raw_values.loc[position]),
                "converted to missing; no value guessed",
            )
        df[column] = numeric_values.astype("Int64")

    if not df["customer_ref"].equals(df["customer_id"]):
        raise ValueError("customer_ref is not an exact duplicate of customer_id")
    statuses = set(df["status"].str.strip().replace("", pd.NA).dropna())
    if statuses != {"completed"}:
        raise ValueError(f"Expected status to be constant 'completed'; found {statuses}")

    price_outlier = pd.Series(False, index=df.index, dtype=bool)
    prices = df["unit_price"].astype("Float64")
    for category in df["category"].dropna().unique():
        category_prices = prices[df["category"].eq(category)].dropna()
        if category_prices.empty:
            continue
        q1 = category_prices.quantile(0.25)
        q3 = category_prices.quantile(0.75)
        spread = q3 - q1
        lower = q1 - 1.5 * spread
        upper = q3 + 1.5 * spread
        in_category = df["category"].eq(category) & prices.notna()
        price_outlier.loc[in_category] = (
            (prices.loc[in_category] < lower) | (prices.loc[in_category] > upper)
        ).to_numpy(dtype=bool)
    df["flag_price_outlier"] = price_outlier

    duplicate_columns = [
        "customer_id",
        "city",
        "category",
        "quantity",
        "unit_price",
        "order_date",
    ]
    df["flag_possible_duplicate"] = df.duplicated(
        subset=duplicate_columns, keep=False
    ).astype(bool)

    df = df.drop(columns=["customer_ref", "status"])
    df = df[OUTPUT_COLUMNS]

    issue_report = pd.DataFrame(
        issues,
        columns=["order_id", "issue", "evidence", "decision"],
    )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    issue_report.to_csv(issue_path, index=False)

    print(f"Wrote {len(df)} rows to {output_path}")
    print(f"Flagged malformed rows: {int(df['flag_malformed_row'].sum())}")
    print(f"Flagged price outliers: {int(df['flag_price_outlier'].sum())}")
    print(f"Flagged possible duplicates: {int(df['flag_possible_duplicate'].sum())}")
    print(f"Wrote {len(issue_report)} issue records to {issue_path}")
    print(f"Raw file SHA-256 (unchanged): {raw_hash}")


if __name__ == "__main__":
    main()
