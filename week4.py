from pathlib import Path

from file_manager import (
    create_sample_csv,
    load_csv_records,
    read_text_safe,
    write_text_report,
)


def main():
    print("=== NextByte Studio - Week 4: Files, Exceptions & Modules ===")

    base_dir = Path(__file__).resolve().parent / "week4_output"
    base_dir.mkdir(exist_ok=True)

    csv_path = base_dir / "records.csv"
    report_path = base_dir / "report.txt"
    missing_path = base_dir / "missing_file.txt"

    create_sample_csv(csv_path)
    records, errors = load_csv_records(csv_path)

    print(f"\nLoaded {len(records)} valid records:")
    for rec in records:
        print(" ", rec)

    print(f"\nCaught {len(errors)} data/file issues:")
    for err in errors:
        print(" ", err)

    write_text_report(report_path, records, errors)
    print("\n--- Saved Report Content ---")
    print(read_text_safe(report_path).strip())

    print("\n--- Missing File Test ---")
    print(read_text_safe(missing_path))


if __name__ == "__main__":
    main()
    