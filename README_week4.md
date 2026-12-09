# Week 4: Files, Exceptions & Modules

## Overview
Demonstrates reading and writing CSV and text files with demo data, handling missing files and invalid/out-of-range values via exceptions, and splitting code into clean modules (`file_manager.py` and `week4.py`).

## Module Structure
- **`file_manager.py`:** Contains custom exception `InvalidRecordError`, sample CSV creation (`create_sample_csv`), score validation (`parse_score`), CSV loading with error collection (`load_csv_records`), summary text report writing (`write_text_report`), and safe text reading (`read_text_safe`).
- **`week4.py`:** Main entry point that imports `file_manager`, runs file read/write and exception-handling tests, and prints the results.

## How to Run
```bash
python3 week4.py


Loads valid student records from records.csv and catches invalid/out-of-range scores (not_a_number, 120.0) along with missing text file errors (FileNotFoundError) without crashing.

    Generates report.txt inside the output directory.

Author

    MD Nahiyan Hasan Abrar

    GitHub: @nahiyanhasanabrar-oss
