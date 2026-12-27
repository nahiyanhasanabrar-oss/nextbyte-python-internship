# Week 7 Capstone: Command-Line Expense Tracker

from __future__ import annotations

import csv
import json
from datetime import date
from pathlib import Path


class ExpenseTracker:
    """CLI Expense Tracker with validation and JSON/CSV persistence."""

    def __init__(self, storage_path: Path):
        self.storage_path = storage_path
        self.expenses: list[dict] = []
        self._load_or_seed()

    def _seed_sample_data(self) -> list[dict]:
        today_str = date.today().isoformat()
        return [
            {
                "id": 1,
                "date": today_str,
                "category": "Food",
                "amount": 250.0,
                "note": "Lunch & tea",
            },
            {
                "id": 2,
                "date": today_str,
                "category": "Transport",
                "amount": 120.0,
                "note": "Local bus fare",
            },
            {
                "id": 3,
                "date": today_str,
                "category": "Tools",
                "amount": 800.0,
                "note": "Domain/hosting note",
            },
        ]

    def _load_or_seed(self) -> None:
        if not self.storage_path.exists():
            self.expenses = self._seed_sample_data()
            self.save()
            return

        try:
            data = json.loads(self.storage_path.read_text(encoding="utf-8"))
            if isinstance(data, list):
                self.expenses = data
            else:
                self.expenses = self._seed_sample_data()
                self.save()
        except (json.JSONDecodeError, OSError):
            self.expenses = self._seed_sample_data()
            self.save()

    def save(self) -> None:
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)
        self.storage_path.write_text(
            json.dumps(self.expenses, indent=2),
            encoding="utf-8",
        )

    def add_expense(self, category: str, amount: float, note: str, entry_date: str | None = None) -> dict:
        clean_category = category.strip().title()
        if not clean_category:
            raise ValueError("Category cannot be empty.")
        if amount <= 0:
            raise ValueError("Amount must be greater than 0.")

        next_id = max((item.get("id", 0) for item in self.expenses), default=0) + 1
        record = {
            "id": next_id,
            "date": (entry_date or date.today().isoformat()).strip(),
            "category": clean_category,
            "amount": round(float(amount), 2),
            "note": note.strip() or "-",
        }
        self.expenses.append(record)
        self.save()
        return record

    def delete_expense(self, expense_id: int) -> bool:
        before = len(self.expenses)
        self.expenses = [item for item in self.expenses if item.get("id") != expense_id]
        if len(self.expenses) < before:
            self.save()
            return True
        return False

    def summary_by_category(self) -> dict[str, float]:
        totals: dict[str, float] = {}
        for item in self.expenses:
            cat = item.get("category", "Other")
            totals[cat] = round(totals.get(cat, 0.0) + float(item.get("amount", 0.0)), 2)
        return dict(sorted(totals.items(), key=lambda x: x[1], reverse=True))

    def total_amount(self) -> float:
        return round(sum(float(item.get("amount", 0.0)) for item in self.expenses), 2)

    def export_csv(self, csv_path: Path) -> Path:
        csv_path.parent.mkdir(parents=True, exist_ok=True)
        with csv_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["id", "date", "category", "amount", "note"])
            writer.writeheader()
            writer.writerows(self.expenses)
        return csv_path


def prompt_float(label: str) -> float:
    while True:
        raw = input(label).strip()
        try:
            value = float(raw)
            if value <= 0:
                print("  [!] Enter a positive number.")
                continue
            return value
        except ValueError:
            print("  [!] Invalid number. Try again.")


def prompt_int(label: str) -> int:
    while True:
        raw = input(label).strip()
        try:
            return int(raw)
        except ValueError:
            print("  [!] Invalid integer. Try again.")


def print_expenses(items: list[dict]) -> None:
    if not items:
        print("  No expenses recorded yet.")
        return
    print("\nID  | Date       | Category   | Amount   | Note")
    print("-" * 58)
    for item in items:
        print(
            f"{item['id']:<3} | {item['date']:<10} | {item['category']:<10} | "
            f"{float(item['amount']):<8.2f} | {item['note']}"
        )


def run_cli() -> None:
    base_dir = Path(__file__).resolve().parent / "week7_data"
    tracker = ExpenseTracker(base_dir / "expenses.json")

    while True:
        print("\n=== NextByte Studio - Week 7 Capstone: Expense Tracker ===")
        print("1. Add expense")
        print("2. List expenses")
        print("3. Summary by category")
        print("4. Delete expense by ID")
        print("5. Export to CSV")
        print("6. Exit")

        choice = input("Choose (1-6): ").strip()

        if choice == "1":
            category = input("Category (e.g., Food, Transport, Bills): ").strip()
            amount = prompt_float("Amount: ")
            note = input("Note (optional): ").strip()
            try:
                rec = tracker.add_expense(category, amount, note)
                print(f"  [OK] Added #{rec['id']} ({rec['category']} - {rec['amount']:.2f})")
            except ValueError as err:
                print(f"  [!] {err}")

        elif choice == "2":
            print_expenses(tracker.expenses)
            print(f"\nTotal Spent: {tracker.total_amount():.2f}")

        elif choice == "3":
            totals = tracker.summary_by_category()
            print("\n--- Category Summary ---")
            for cat, amt in totals.items():
                print(f"  - {cat}: {amt:.2f}")
            print(f"Total Spent: {tracker.total_amount():.2f}")

        elif choice == "4":
            exp_id = prompt_int("Enter expense ID to delete: ")
            if tracker.delete_expense(exp_id):
                print(f"  [OK] Deleted expense #{exp_id}.")
            else:
                print(f"  [!] Expense #{exp_id} not found.")

        elif choice == "5":
            out_csv = tracker.export_csv(base_dir / "expenses_export.csv")
            print(f"  [OK] Exported to {out_csv}")

        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("  [!] Choose a valid option between 1 and 6.")


if __name__ == "__main__":
    run_cli()