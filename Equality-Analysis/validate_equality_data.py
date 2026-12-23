""""Validate the Deloitte equality-analysis CSV without inferring blank classes."""
from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
from typing import Any

REQUIRED_COLUMNS = ["Factory", "Job Role", "Equality Score", "Equality class"]


def validate_equality_csv(path: str | Path) -> dict[str, Any]:
    """Report schema, completeness, finite numeric-score and duplicate-key checks."""
    csv_path = Path(path)
    if not csv_path.is_file():
        raise FileNotFoundError(f"Equality dataset not found: {csv_path}")

    with csv_path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        headers = reader.fieldnames or []
        missing_columns = [column for column in REQUIRED_COLUMNS if column not in headers]
        rows = list(reader)

    missing_identity_rows = []
    invalid_score_rows = []
    seen_pairs: set[tuple[str, str]] = set()
    duplicate_pairs = []
    for line_number, row in enumerate(rows, start=2):
        factory = (row.get("Factory") or "").strip()
        role = (row.get("Job Role") or "").strip()
        score = (row.get("Equality Score") or "").strip()

        if not factory or not role:
            missing_identity_rows.append(line_number)
        pair = (factory, role)
        if factory and role:
            if pair in seen_pairs:
                duplicate_pairs.append({"line": line_number, "factory": factory, "job_role": role})
            seen_pairs.add(pair)

        try:
            numeric_score = float(score)
        except (TypeError, ValueError):
            invalid_score_rows.append(line_number)
        else:
            if not math.isfinite(numeric_score):
                invalid_score_rows.append(line_number)

    unclassified_rows = sum(
        not (row.get("Equality class") or "").strip() for row in rows
    )
    schema_valid = not missing_columns
    data_valid = (
        schema_valid
        and bool(rows)
        and not missing_identity_rows
        and not invalid_score_rows
        and not duplicate_pairs
    )

    return {
        "source_file": csv_path.name,
        "row_count": len(rows),
        "factory_count": len({(row.get("Factory") or "").strip() for row in rows if (row.get("Factory") or "").strip()}),
        "job_role_count": len({(row.get("Job Role") or "").strip() for row in rows if (row.get("Job Role") or "").strip()}),
        "missing_columns": missing_columns,
        "missing_identity_rows": missing_identity_rows,
        "invalid_score_rows": invalid_score_rows,
        "duplicate_pairs": duplicate_pairs,
        "unclassified_rows": unclassified_rows,
        "schema_valid": schema_valid,
        "data_valid": data_valid,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate the equality-analysis CSV.")
    parser.add_argument(
        "--data",
        type=Path,
        default=Path(__file__).with_name("equality_table.csv"),
    )
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    report = validate_equality_csv(args.data)
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    if not report["data_valid"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
