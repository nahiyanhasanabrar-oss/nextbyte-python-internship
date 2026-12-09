import csv
from pathlib import Path


class InvalidRecordError(Exception):
    """Raised when a record contains invalid or out-of-range values."""


def create_sample_csv(csv_path: Path) -> None:
    """Create a sample CSV file with demo student records."""
    rows = [
        ["student_id", "name", "track", "score"],
        ["S01", "Amina Rahman", "Python Backend", "91.5"],
        ["S02", "Tariq Hasan", "Django API", "85.0"],
        ["S03", "Bad Score", "Python Backend", "not_a_number"],
        ["S04", "Out Of Range", "Django API", "120"],
    ]
    try:
        with csv_path.open("w", newline="", encoding="utf-8") as file:
            csv.writer(file).writerows(rows)
    except OSError as exc:
        raise RuntimeError(f"Failed to write CSV '{csv_path}': {exc}") from exc


def parse_score(raw_value: str) -> float:
    """Validate score between 0 and 100."""
    try:
        score = float(raw_value.strip())
    except (ValueError, AttributeError) as exc:
        raise InvalidRecordError(f"Invalid score '{raw_value}'") from exc

    if not (0.0 <= score <= 100.0):
        raise InvalidRecordError(f"Score out of range (0-100): {score}")
    return score


def load_csv_records(csv_path: Path) -> tuple[list[dict], list[str]]:
    """Read CSV records and collect row validation/file errors."""
    records = []
    errors = []

    try:
        with csv_path.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for line_no, row in enumerate(reader, start=2):
                try:
                    sid = (row.get("student_id") or "").strip()
                    name = (row.get("name") or "").strip()
                    track = (row.get("track") or "").strip()
                    if not sid or not name or not track:
                        raise InvalidRecordError(f"Missing required field on line {line_no}")
                    score = parse_score(row.get("score") or "")
                    records.append({"id": sid, "name": name, "track": track, "score": score})
                except InvalidRecordError as err:
                    errors.append(f"Line {line_no}: {err}")
    except FileNotFoundError:
        errors.append(f"CSV file not found: '{csv_path}'")
    except OSError as exc:
        errors.append(f"Error reading CSV '{csv_path}': {exc}")

    return records, errors


def write_text_report(txt_path: Path, records: list[dict], errors: list[str]) -> None:
    """Write summary to a text file."""
    lines = [
        "=== Week 4 Summary Report ===",
        f"Valid Records: {len(records)}",
        f"Errors Handled: {len(errors)}",
        "",
        "Valid Entries:",
    ]
    for r in records:
        lines.append(f"- {r['id']} | {r['name']} | {r['track']} | {r['score']}")

    lines.append("\nHandled Errors:")
    for e in errors:
        lines.append(f"- {e}")

    try:
        txt_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    except OSError as exc:
        raise RuntimeError(f"Failed to write text file '{txt_path}': {exc}") from exc


def read_text_safe(txt_path: Path) -> str:
    """Safely read a text file and handle missing file errors."""
    try:
        return txt_path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return f"Handled FileNotFoundError: '{txt_path}' does not exist."
    except OSError as exc:
        return f"Handled OSError on '{txt_path}': {exc}"