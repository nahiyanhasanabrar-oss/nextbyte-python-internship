# Week 6: Data Processing (CSV Cleaning & Summary)

import csv
from pathlib import Path


def write_demo_dataset(raw_csv: Path) -> None:
    """Create a demo sales/task CSV dataset including dirty rows for cleaning."""
    rows = [
        ["order_id", "category", "amount", "status"],
        ["ORD-101", "Backend", "1200.00", "completed"],
        ["ORD-102", "Frontend", "850.50", "completed"],
        ["ORD-102", "Frontend", "850.50", "completed"],  # duplicate
        ["ORD-103", "Backend", "", "completed"],         # missing amount
        ["ORD-104", "QA", "bad_value", "completed"],     # invalid amount
        ["ORD-105", "Data", "1500.00", "cancelled"],     # excluded from revenue
        ["ORD-106", "Data", "640.00", "completed"],
    ]
    with raw_csv.open("w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(rows)


def clean_and_summarize(raw_csv: Path, cleaned_csv: Path, summary_txt: Path) -> None:
    seen_ids = set()
    cleaned_rows = []
    stats = {
        "total_rows": 0,
        "duplicates_removed": 0,
        "invalid_rows_skipped": 0,
        "cancelled_skipped": 0,
    }
    by_category = {}

    with raw_csv.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            stats["total_rows"] += 1
            order_id = (row.get("order_id") or "").strip()
            category = (row.get("category") or "").strip() or "Uncategorized"
            status = (row.get("status") or "").strip().lower()
            raw_amount = (row.get("amount") or "").strip()

            if not order_id or order_id in seen_ids:
                stats["duplicates_removed"] += 1
                continue

            try:
                amount = float(raw_amount)
                if amount < 0:
                    raise ValueError("Negative amount")
            except ValueError:
                stats["invalid_rows_skipped"] += 1
                continue

            seen_ids.add(order_id)
            clean_record = {
                "order_id": order_id,
                "category": category,
                "amount": f"{amount:.2f}",
                "status": status or "unknown",
            }
            cleaned_rows.append(clean_record)

            if status == "cancelled":
                stats["cancelled_skipped"] += 1
                continue

            by_category[category] = by_category.get(category, 0.0) + amount

    with cleaned_csv.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["order_id", "category", "amount", "status"])
        writer.writeheader()
        writer.writerows(cleaned_rows)

    completed_total = sum(by_category.values())
    lines = [
        "=== NextByte Studio - Week 6 Data Summary ===",
        f"Total raw rows read      : {stats['total_rows']}",
        f"Duplicates removed       : {stats['duplicates_removed']}",
        f"Invalid rows skipped     : {stats['invalid_rows_skipped']}",
        f"Cancelled rows excluded  : {stats['cancelled_skipped']}",
        f"Cleaned records saved    : {len(cleaned_rows)}",
        f"Completed revenue total  : {completed_total:.2f}",
        "",
        "Revenue by Category (Completed):",
    ]
    for cat, total in sorted(by_category.items()):
        lines.append(f"  - {cat}: {total:.2f}")

    summary_text = "\n".join(lines) + "\n"
    summary_txt.write_text(summary_text, encoding="utf-8")
    print(summary_text.strip())


def main():
    out_dir = Path(__file__).resolve().parent / "week6_output"
    out_dir.mkdir(exist_ok=True)

    raw_csv = out_dir / "raw_orders.csv"
    cleaned_csv = out_dir / "cleaned_orders.csv"
    summary_txt = out_dir / "summary.txt"

    write_demo_dataset(raw_csv)
    clean_and_summarize(raw_csv, cleaned_csv, summary_txt)
    print(f"\nSaved cleaned CSV -> {cleaned_csv.name}")
    print(f"Saved summary     -> {summary_txt.name}")


if __name__ == "__main__":
    main()